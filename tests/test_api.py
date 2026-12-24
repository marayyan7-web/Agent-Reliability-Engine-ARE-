from fastapi.testclient import TestClient
from are.api import app

def test_health():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_demo_evaluation():
    client = TestClient(app)
    response = client.post("/api/v1/evaluations", json={
        "case": {"name": "echo", "input": "hi", "expected": "hi"},
        "agent": "echo"
    })
    assert response.status_code == 200
    assert response.json()["passed"] is True
