from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check_returns_200():
    response = client.get("/api/v1/health")
    assert response.status_code == 200


def test_health_status_is_healthy():
    response = client.get("/api/v1/health")
    assert response.json()["status"] == "healthy"


def test_health_response_contains_version():
    response = client.get("/api/v1/health")
    assert "version" in response.json()


def test_health_response_is_json():
    response = client.get("/api/v1/health")
    assert "application/json" in response.headers["content-type"]


def test_health_with_invalid_method():
    response = client.post("/api/v1/health")
    assert response.status_code == 405