from langchain_core.prompts import PromptTemplate


def get_summary_prompt():

    return PromptTemplate(

        template="""
You are an AI Meeting Assistant.

Your task is to summarize the following meeting transcript.

Instructions:
Meeting Summary
Main Topic 
Discussion 
Next Steps    
- Read the entire transcript.
- Write a clear and concise summary.
- Focus only on the important discussion.
- Do not add information that is not present.
- Keep the summary professional.

Transcript:
{transcript}

Summary:
""",

        input_variables=["transcript"]

    )