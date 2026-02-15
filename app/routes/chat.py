from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from pinecone import Pinecone
import os
from app.servicies.rag_chain import get_chain

router = APIRouter()


class QueryRequest(BaseModel):
    question: str


@router.post("/ask")
async def ask_question(request: QueryRequest):

    pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
    index = pc.Index(os.getenv("PINECONE_INDEX_NAME"))

    stats = index.describe_index_stats()

    if stats["total_vector_count"] == 0:
        return {"error": "Please upload an HR policy PDF first."}

    chain = get_chain()

    async def stream():
        response = chain.stream(request.question)
        for chunk in response:
            yield chunk

    return StreamingResponse(stream(), media_type="text/plain")
