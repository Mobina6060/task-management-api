
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_get_users():
    response = client.get("/users")
    assert response.status_code == 200


def test_create_user():
    response = client.post(
        "/users",
        params={
            "user_id": 9001,
            "name": "Test User",
            "email": "test@example.com"
        }
    )
    assert response.status_code == 200
    assert response.json()["id"] == 9001


def test_get_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200


def test_create_task():
    response = client.post(
        "/tasks",
        params={
            "task_id": 9001,
            "title": "Test Task",
            "description": "Testing API"
        }
    )
    assert response.status_code == 200
    assert response.json()["id"] == 9001
