from backend.app import create_app
from backend.config import Settings
from fastapi.testclient import TestClient


def test_healthz_returns_service_identity() -> None:
    settings = Settings(environment="test", service_name="pqc-api-test")
    client = TestClient(create_app(settings))

    response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json()["service"] == "pqc-api-test"
    assert response.headers["x-correlation-id"]
