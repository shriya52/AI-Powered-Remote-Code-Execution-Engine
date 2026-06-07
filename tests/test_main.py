from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_job():

    response = client.post(
        "/jobs",
        json={
            "language": "python",
            "source_code": "print('hello')"
        }
    )

    assert response.status_code == 200

def test_invalid_job():

    response = client.post(
        "/jobs",
        json={
            "language": "p",
            "source_code": ""
        }
    )

    assert response.status_code == 422