from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.routes.chat import router as chat_router
from app.routes.ingest import router as ingest_router

app = FastAPI(title="HR RAG Assistant")

app.include_router(chat_router)
app.include_router(ingest_router)

# Serve static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/")
def serve_frontend():
    return FileResponse("app/static/index.html")


@app.get("/health")
def health():
    return {"status": "ok"}
