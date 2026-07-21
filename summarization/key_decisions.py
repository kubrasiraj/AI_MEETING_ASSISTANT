from prompts.decision_prompt import get_decision_prompt
from utils.chunking import run_map_reduce


def extract_key_decisions(transcript, llm):
    return run_map_reduce(
        transcript,
        llm,
        get_decision_prompt,
        combine_instruction=(
            "You are an AI Meeting Assistant. Combine the following partial "
            "lists of key decisions into one final, de-duplicated list under "
            "the heading '# Key Decisions'. If none exist anywhere, return "
            "'No key decisions were made during the meeting.'"
        ),
    )