


from langchain_core.documents import Document


def create_document(transcript):

    doc = Document(
        page_content=transcript,
        metadata={
            "source": "meeting_audio"
        }
    )

    return [doc]
