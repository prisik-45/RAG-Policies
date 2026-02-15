from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.dependencies import vector_store


def ingest_pdf(pdf_path: str):
    # Clear old vectors (overwrite behavior)
    try:
        vector_store.delete(delete_all=True)
    except Exception:
        pass

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
    )

    chunks = splitter.split_documents(documents)

    vector_store.add_documents(chunks)

    return len(chunks)
