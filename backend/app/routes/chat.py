import uuid

from fastapi import APIRouter, HTTPException

from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.conversation_memory import conversation_memory
from app.services.llm_service import generate_answer, format_sources
from app.services.retriever import retrieve


router = APIRouter(prefix="/api", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=422, detail="Question cannot be empty")

    conversation_id = request.conversation_id or f"session_{uuid.uuid4().hex}"
    history = conversation_memory.get(conversation_id)

    follow_up_question = question
    if history:
        recent = " ".join(
            f"{message['role']}: {message['content']}"
            for message in history[-6:]
        )
        follow_up_question = f"{recent}\nCurrent question: {question}"

    try:
        retrieved = retrieve(follow_up_question)
        answer, grounded, score = generate_answer(
            question,
            retrieved,
            history,
        )
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Chat service unavailable: {exc}",
        ) from exc

    conversation_memory.add(conversation_id, "customer", question)
    conversation_memory.add(conversation_id, "assistant", answer)

    return ChatResponse(
        answer=answer,
        sources=format_sources(retrieved),
        grounded=grounded,
        relevance_score=score,
    )
