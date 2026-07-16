from langchain_core.prompts import PromptTemplate


def get_action_prompt():

    return PromptTemplate(
        template="""
You are an AI Meeting Assistant.

Your task is to identify action items from the meeting transcript.

Rules:
- Actions
- Use ONLY the transcript.
- Do not invent tasks.
- Extract only tasks that participants are expected to perform.
- If a deadline is mentioned, include it.
- If no action items exist, return:
"No action items found."

Format:
Format:

# Action Items

- Clearly describe each task.
- Mention the responsible person or team in parentheses if available.
- Mention deadlines if available.
- Keep each action item concise and professional.

Transcript:
{transcript}

Action Items:
""",
        input_variables=["transcript"]
    )