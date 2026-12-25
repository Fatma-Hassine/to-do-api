"""Tests : ajouter et afficher des tâches."""

import pytest
from fastapi.testclient import TestClient

from app.main import app, tasks

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_tasks():
    """Vide la liste avant chaque test, pour des tests indépendants."""
    tasks.clear()


def test_create_task():
    response = client.post("/tasks", json={"title": "Réviser Docker"})
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Réviser Docker"
    assert body["done"] is False
    assert tasks[body["id"]].title == "Réviser Docker"


def test_created_tasks_have_different_ids():
    first = client.post("/tasks", json={"title": "A"}).json()
    second = client.post("/tasks", json={"title": "B"}).json()
    assert first["id"] != second["id"]


@pytest.mark.parametrize("payload", [{}, {"title": ""}, {"title": "x" * 101}])
def test_create_task_rejects_invalid_title(payload):
    assert client.post("/tasks", json=payload).status_code == 422
    assert tasks == {}


def test_list_tasks_is_empty_at_start():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_list_tasks_returns_created_tasks():
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B"})
    assert [task["title"] for task in client.get("/tasks").json()] == ["A", "B"]


def test_get_one_task():
    created = client.post("/tasks", json={"title": "A"}).json()
    response = client.get(f"/tasks/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_get_unknown_task_returns_404():
    response = client.get("/tasks/999999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}
