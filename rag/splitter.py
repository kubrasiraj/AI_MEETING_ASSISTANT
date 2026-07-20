from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    spliter=RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=400,

    )

    chunks=spliter.split_documents(documents)
    return chunks
