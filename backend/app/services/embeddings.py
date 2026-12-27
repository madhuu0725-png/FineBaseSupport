import httpx
from app.config import settings

EMBED_URL = (
    "https://generativelanguage."
    "https://googleapis.com"
    "text-embedding-004:embedContent"
)

def _call_gemini_embed(text: str, task_type: str) -> list[float]:
    if not settings.llm_api_key:
        raise ValueError("LLM_API_KEY is missing in environment variables.")

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": settings.llm_api_key,
    }
    payload = {
        "model": "models/text-embedding-004",
        "content": {"parts": [{"text": text}]},
        "taskType": task_type,
    }
    response = httpx.post(
        EMBED_URL,
        headers=headers,
        json=payload,
        timeout=30.0,
    )
    response.raise_for_status()
    return response.json()["embedding"]["values"]

def embed_texts(texts: list[str]) -> list[list[float]]:
    return [_call_gemini_embed(text, "RETRIEVAL_DOCUMENT") for text in texts]

def embed_query(text: str) -> list[float]:
    return _call_gemini_embed(text, "RETRIEVAL_QUERY")