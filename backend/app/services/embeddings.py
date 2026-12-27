import google.generativeai as genai
from app.config import settings

def _configure_genai():
    if not settings.llm_api_key:
        raise ValueError("LLM_API_KEY is missing in environment variables.")
    genai.configure(api_key=settings.llm_api_key)

def embed_texts(texts: list[str]) -> list[list[float]]:
    _configure_genai()
    embeddings = []
    for text in texts:
        result = genai.embed_content(
            model="models/text-embedding-004",
            content=text,
            task_type="retrieval_document",
        )
        embeddings.append(result["embedding"])
    return embeddings

def embed_query(text: str) -> list[float]:
    _configure_genai()
    result = genai.embed_content(
        model="models/text-embedding-004",
        content=text,
        task_type="retrieval_query",
    )
    return result["embedding"]