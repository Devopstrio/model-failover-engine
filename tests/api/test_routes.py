from fastapi.testclient import TestClient
from src.model_failover_engine.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_failover_execute_endpoint():
    payload = {"primary_model": "gpt-4o", "prompt": "Synthesize resilience code"}
    response = client.post("/api/v1/failover/execute", json=payload)
    assert response.status_code == 200
    assert response.json()["resolved_model"] == "claude-3-5-sonnet"

def test_get_chains_endpoint():
    response = client.get("/api/v1/failover/chains")
    assert response.status_code == 200
    assert "gpt-4o" in response.json()
