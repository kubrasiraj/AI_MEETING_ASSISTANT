from prompts.summary_prompt import get_summary_prompt
from utils.chunking import run_map_reduce      # ← naya import


def generate_summary(transcript, llm):
    return run_map_reduce(                      # ← ab seedha yeh function call hota hai
        transcript,
        llm,
        get_summary_prompt,                      # ← wahi prompt function, bas () lagaye bina pass kiya
        combine_instruction=(
            "You are an AI Meeting Assistant. Combine the following partial "
            "meeting summaries into one clear, non-repetitive summary with "
            "sections: Meeting Summary, Main Topic, Discussion, Next Steps."
        ),
    )