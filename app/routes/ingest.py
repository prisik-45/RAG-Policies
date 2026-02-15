from fastapi import APIRouter, UploadFile, File
from tempfile import NamedTemporaryFile
import shutil
from app.dependencies import vector_store
from app.servicies.ingest_services import ingest_pdf

router = APIRouter()


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files are allowed."}

    with NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        shutil.copyfileobj(file.file, temp_file)
        temp_path = temp_file.name

    chunk_count = ingest_pdf(temp_path)
    
    

    return {
        "message": "PDF uploaded and ingested successfully.",
        "chunks_created": chunk_count
    }
