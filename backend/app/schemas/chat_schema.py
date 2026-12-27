from typing import Literal

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    conversation_id: str | None = Field(default=None, max_length=100)


class SourceReference(BaseModel):
    document: str
    section: str | None = None
    page: int | None = None
    policy_reference: str | None = None
    category: str | None = None
    score: float | None = None


class ChatResponse(BaseModel):
    answer: str
    sources: list[SourceReference]
    grounded: bool
    relevance_score: float | None = None
