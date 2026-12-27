from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    llm_api_key: str = ""
    llm_model: str = "gemini-1.5-flash"
    llm_provider: str = "gemini"
    embedding_model: str = "all-MiniLM-L6-v2"
    vector_db_path: str = "./vector_store"
    chroma_collection: str = "finbase_policies"
    frontend_url: str = "http://localhost:5173"

    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parents[1] / ".env"),
        extra="ignore",
    )


settings = Settings()
