from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


def ask_question(question, retriever, llm):
    """
    Answer user questions using the meeting transcript stored in RAG.
    """

    # Retrieve relevant chunks
    documents = retriever.invoke(question)

    context = "\n\n".join(
        [doc.page_content for doc in documents]
    )

    prompt = ChatPromptTemplate.from_template(
        """
You are an AI Meeting Assistant.

Answer ONLY from the meeting transcript below.

If the answer is not available in the transcript, reply:

"I couldn't find that information in the meeting transcript."

Meeting Transcript:
{context}

Question:
{question}

Answer:
"""
    )

    chain = (
        prompt
        | llm
        | StrOutputParser()
    )

    response = chain.invoke(
        {
            "context": context,
            "question": question
        }
    )

    return response