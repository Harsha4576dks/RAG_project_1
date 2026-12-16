
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


def test_empty_question():

    response = client.post(
        "/chat/ask",
        json={"question": ""}
    )

    assert response.status_code == 422