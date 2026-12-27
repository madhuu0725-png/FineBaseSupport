import httpx
from app.config import settings

GEMINI_EMBED_URL = "https://googleapis.com"


def _call_gemini_embed(text: str, task_type: str) -> list[float]:
    if not settings.llm_api_key:
        raise ValueError("LLM_API_KEY is missing in environment variables.")

    payload = {
        "model": "models/text-embedding-004",
        "content": {"parts": [{"text": text}]},
        "taskType": task_type,
    }
    response = httpx.post(
        f"{GEMINI_EMBED_URL}?key={settings.llm_api_key}",
        json=payload,
        timeout=30.0,
    )
    response.raise_for_status()
    return response.json()["embedding"]["values"]


def embed_texts(texts: list[str]) -> list[list[float]]:
    return [_call_gemini_embed(text, "RETRIEVAL_DOCUMENT") for text in texts]


def embed_query(text: str) -> list[float]:
    return _call_gemini_embed(text, "RETRIEVAL_QUERY")