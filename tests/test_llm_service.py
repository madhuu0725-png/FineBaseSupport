from app.services.llm_service import generate_answer


def test_no_retrieval_abstains():
    answer, grounded, score = generate_answer("Does FinBase offer home loans?", [])
    assert grounded is False
    assert score is None
    assert "couldn't find" in answer.lower()


def test_no_llm_key_returns_retrieved_context(monkeypatch):
    from app.config import settings

    monkeypatch.setattr(settings, "llm_api_key", "")
    answer, grounded, score = generate_answer(
        "What is the minimum FD deposit?",
        [{"text": "Minimum FD Deposit: INR 1,000.", "metadata": {}, "score": 0.91}],
    )
    assert grounded is True
    assert score == 0.91
    assert "INR 1,000" in answer
