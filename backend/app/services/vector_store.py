import hashlib
from pathlib import Path

import chromadb

from app.config import settings


def get_collection():
    path = Path(settings.vector_db_path)
    path.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(path))
    return client.get_or_create_collection(
        name=settings.chroma_collection,
        metadata={"hnsw:space": "cosine"},
    )


def _chunk_id(record: dict) -> str:
    payload = (
        record["text"]
        + str(record["metadata"].get("source", ""))
        + str(record["metadata"].get("page", ""))
        + str(record["metadata"].get("chunk_index", ""))
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def index_chunks(chunks: list[dict], embeddings: list[list[float]]) -> int:
    if not chunks:
        return 0

    collection = get_collection()
    ids = [_chunk_id(chunk) for chunk in chunks]
    existing = set(collection.get(ids=ids, include=[]).get("ids", []))
    new_items = [
        (chunk_id, chunk)
        for chunk_id, chunk in zip(ids, chunks)
        if chunk_id not in existing
    ]

    if not new_items:
        return 0

    collection.add(
        ids=[item[0] for item in new_items],
        documents=[item[1]["text"] for item in new_items],
        embeddings=[
            embeddings[index]
            for index, chunk_id in enumerate(ids)
            if chunk_id not in existing
        ],
        metadatas=[item[1]["metadata"] for item in new_items],
    )
    return len(new_items)
