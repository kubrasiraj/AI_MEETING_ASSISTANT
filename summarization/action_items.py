from prompts.action_prompt import get_action_prompt


def extract_action_items(transcript, llm):

    prompt = get_action_prompt()

    final_prompt = prompt.invoke(
        {
            "transcript": transcript
        }
    )

    response = llm.invoke(final_prompt)

    return response.content