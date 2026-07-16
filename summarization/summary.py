from prompts.summary_prompt import get_summary_prompt


def generate_summary(transcript, llm):

    prompt = get_summary_prompt()

    final_prompt = prompt.invoke(
        {
            "transcript": transcript
        }
    )

    response = llm.invoke(final_prompt)

    return response.content