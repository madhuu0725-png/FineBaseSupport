from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routes.chat import router as chat_router
from app.services.chunking import split_records
from app.services.document_loader import load_directory
from app.services.embeddings import embed_texts
from app.services.preprocessing import clean_text
from app.services.vector_store import index_chunks


app = FastAPI(
    title="FinBase Customer Support Assistant",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        settings.frontend_url,
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)


@app.on_event("startup")
def index_supplied_documents() -> None:
    data_directory = Path(__file__).resolve().parents[1] / "data"
    if not data_directory.exists():
        return

    records = load_directory(data_directory)
    cleaned_records = []
    for record in records:
        cleaned = clean_text(record["text"])
        if cleaned:
            cleaned_records.append(
                {
                    "text": cleaned,
                    "metadata": record["metadata"],
                }
            )

    chunks = split_records(cleaned_records)
    if chunks:
        embeddings = embed_texts([chunk["text"] for chunk in chunks])
        index_chunks(chunks, embeddings)


@app.get("/")
def home():
    return {"message": "FinBase API is running"}
