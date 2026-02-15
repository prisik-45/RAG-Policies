from langchain_huggingface import (
    HuggingFaceEndpointEmbeddings,
    HuggingFaceEndpoint,
    ChatHuggingFace,
)
from langchain_pinecone import PineconeVectorStore

from app.config import settings


# -------- Embeddings --------
embeddings = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L12-v2",
    huggingfacehub_api_token=settings.HUGGINGFACE_TOKEN,
)

# -------- Vector Store --------
vector_store = PineconeVectorStore(
    index_name=settings.PINECONE_INDEX_NAME,
    embedding=embeddings,
)

retriever = vector_store.as_retriever(search_kwargs={"k": 3})


# -------- LLM --------
llm_endpoint = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    temperature=0.3,
    huggingfacehub_api_token=settings.HUGGINGFACE_TOKEN,
)

chat_model = ChatHuggingFace(llm=llm_endpoint)
