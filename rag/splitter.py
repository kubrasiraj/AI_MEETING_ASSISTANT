from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    spliter=RecursiveCharacterTextSplitter(
        chunk_size=3000,
        chunk_overlap=600,

    )

    chunks=spliter.split_documents(documents)
    return chunks
