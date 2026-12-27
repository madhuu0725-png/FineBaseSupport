from app.services.embeddings import embed_query
from app.services.vector_store import get_collection


MIN_RELEVANCE = 0.42


def retrieve(question: str, top_k: int = 4) -> list[dict]:
    collection = get_collection()
    if collection.count() == 0:
        return []

    query_embedding = embed_query(question)
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )

    retrieved: list[dict] = []
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    for document, metadata, distance in zip(documents, metadatas, distances):
        similarity = 1.0 - float(distance)
        if similarity >= MIN_RELEVANCE:
            retrieved.append(
                {"text": document, "metadata": metadata, "score": similarity}
            )
    return retrieved
