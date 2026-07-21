from prompts.action_prompt import get_action_prompt
from utils.chunking import run_map_reduce


def extract_action_items(transcript, llm):
    return run_map_reduce(
        transcript,
        llm,
        get_action_prompt,
        combine_instruction=(
            "You are an AI Meeting Assistant. Combine the following partial "
            "lists of action items into one final, de-duplicated list under "
            "the heading '# Action Items'. If none exist anywhere, return "
            "'No action items found.'"
        ),
    )