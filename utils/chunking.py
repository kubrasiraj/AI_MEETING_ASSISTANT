"""
Chunking helper for long transcripts.

Problem 1: Groq's llama-3.1-8b-instant has a small tokens-per-minute (TPM)
limit on the on-demand tier (6000 TPM). Long meeting transcripts sent in
a single request can exceed this and get rejected with a 413 error.

Problem 2: Even after splitting into chunks, sending multiple chunk
requests back-to-back within the same minute can still trip the same
6000 TPM limit, causing a 429 "rate limit reached" error.

Fix:
- Split the transcript into smaller chunks (map step).
- Wait a short pause between each chunk request so we don't burst
  through the per-minute limit.
- If Groq still returns a 429, automatically wait and retry a few times
  (using the wait time Groq suggests when available).
- Combine the partial results into one final answer (reduce step).
"""

import re
import time

from langchain_text_splitters import RecursiveCharacterTextSplitter

# ~4 characters per token on average for English text.
CHUNK_CHAR_SIZE = 9000
CHUNK_CHAR_OVERLAP = 500

# Pause (in seconds) between each chunk request, so we don't send too
# many tokens to Groq within the same 60-second window.
PAUSE_BETWEEN_CALLS = 8

# How many times to retry a single call if Groq returns a 429.
MAX_RETRIES = 4


def split_transcript(transcript: str) -> list[str]:
    """Split a long transcript into smaller overlapping text chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_CHAR_SIZE,
        chunk_overlap=CHUNK_CHAR_OVERLAP,
    )
    return splitter.split_text(transcript)


def _extract_wait_seconds(error_message: str, default: float = 5.0) -> float:
    """
    Groq's error message often includes something like
    'Please try again in 750ms' or 'in 2.5s'. Try to read that so we
    wait exactly as long as needed instead of guessing.
    """
    match = re.search(r"try again in ([\d.]+)(ms|s)", error_message)
    if not match:
        return default
    value, unit = match.groups()
    value = float(value)
    return value / 1000 if unit == "ms" else value


def _safe_invoke(llm, prompt):
    """
    Call llm.invoke(prompt), automatically retrying on Groq 429 rate
    limit errors instead of crashing the whole pipeline.
    """
    for attempt in range(MAX_RETRIES):
        try:
            return llm.invoke(prompt)
        except Exception as e:
            message = str(e)
            is_rate_limit = "429" in message or "rate_limit_exceeded" in message
            if not is_rate_limit or attempt == MAX_RETRIES - 1:
                raise
            wait_time = _extract_wait_seconds(message) + 1  # +1s safety margin
            time.sleep(wait_time)
    # Should never reach here, but keeps linters happy.
    return llm.invoke(prompt)


def run_map_reduce(transcript: str, llm, prompt_fn, combine_instruction: str) -> str:
    """
    Run `prompt_fn` (a function returning a PromptTemplate with a
    {transcript} variable) over each chunk of `transcript`, then combine
    the partial outputs into a single final result.
    """
    chunks = split_transcript(transcript)

    # Small transcript -> just run it once, same as before.
    if len(chunks) == 1:
        prompt = prompt_fn()
        final_prompt = prompt.invoke({"transcript": chunks[0]})
        response = _safe_invoke(llm, final_prompt)
        return response.content

    # Larger transcript -> summarize each chunk separately (map step),
    # pausing between calls to respect the per-minute token limit.
    partial_results = []
    for i, chunk in enumerate(chunks):
        prompt = prompt_fn()
        final_prompt = prompt.invoke({"transcript": chunk})
        response = _safe_invoke(llm, final_prompt)
        partial_results.append(response.content)

        if i < len(chunks) - 1:
            time.sleep(PAUSE_BETWEEN_CALLS)

    # Combine all partial outputs into one final answer (reduce step).
    combined_text = "\n\n".join(partial_results)
    reduce_prompt = f"""{combine_instruction}

Here are the partial results from different sections of the same meeting:

{combined_text}

Final combined result:
"""
    time.sleep(PAUSE_BETWEEN_CALLS)
    final_response = _safe_invoke(llm, reduce_prompt)
    return final_response.content