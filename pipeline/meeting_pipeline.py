from transcription.whisper_model import transcribe_audio
from model.llm import createllm

from summarization.summary import generate_summary
from summarization.action_items import extract_action_items
from summarization.key_decisions import extract_key_decisions

from rag.rag_pipeline import initialize_rag


def process_meeting(audio_path):

    # Step 1: Transcribe audio
    transcript = transcribe_audio(audio_path)

    # Step 2: Load LLM
    llm = createllm()

    # Step 3: Generate summary
    summary = generate_summary(
        transcript,
        llm
    )

    # Step 4: Extract action items
    actions = extract_action_items(
        transcript,
        llm
    )

    # Step 5: Extract key decisions
    decisions = extract_key_decisions(
        transcript,
        llm
    )

    # Step 6: Build RAG
    retriever = initialize_rag(
        transcript
    )

    return {
        "transcript": transcript,
        "summary": summary,
        "actions": actions,
        "decisions": decisions,
        "retriever": retriever,
        "llm": llm
    }