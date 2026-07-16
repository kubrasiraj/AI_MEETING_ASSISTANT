from langchain_core.prompts import PromptTemplate


def get_decision_prompt():

    return PromptTemplate(
        template="""
You are an AI Meeting Assistant.

Your task is to identify the important decisions made during the meeting.

Rules:
- decisions
- Identify only the decisions that were explicitly agreed upon.
- Rewrite decisions in a concise and professional manner.
- Do not simply copy sentences from the transcript.
- Do not include tasks, deadlines, or future plans.
- A decision represents an agreement, choice, or conclusion reached during the meeting.

If no explicit decisions are mentioned, return exactly:

No key decisions were made during the meeting.

Format:

# Key Decisions

- Decision 1
- Decision 2
- Decision 3

Transcript:
{transcript}

Key Decisions:
""",
        input_variables=["transcript"]
    )