from prompts.decision_prompt import get_decision_prompt


def extract_key_decisions(transcript, llm):

    prompt = get_decision_prompt()

    final_prompt = prompt.invoke(
        {
            "transcript": transcript
        }
    )

    response = llm.invoke(final_prompt)

    return response.content