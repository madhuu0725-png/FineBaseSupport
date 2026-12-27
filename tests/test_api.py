from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "FinBase API is running"


def test_empty_question_is_rejected():
    response = client.post("/api/chat", json={"question": "   "})
    assert response.status_code == 422
