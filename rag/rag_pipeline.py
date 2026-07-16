from langchain_core.documents import Document

from model.llm import createllm
from rag.splitter import split_documents
from rag.embeddings import create_embeddings
from rag.vectors import create_vectorstore
from rag.reteriver import create_retriever


def initialize_rag(transcript):

    # Convert transcript into a LangChain Document
    docs = [
        Document(page_content=transcript)
    ]

    # Split transcript into chunks
    chunks = split_documents(docs)

    # Create embeddings
    embeddings = create_embeddings()

    # Create vector database
    vectorstore = create_vectorstore(
        chunks,
        embeddings
    )

    # Create retriever
    retriever = create_retriever(
        vectorstore
    )

    return retriever