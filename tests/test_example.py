"""API tests using FastAPI's TestClient (no running server needed).

`TestClient` drives the app in-process, hitting the same routing, pydantic
validation and serialisation the browser does.
"""

import pytest
from fastapi.testclient import TestClient

from src.backend.main import app


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


def test_list_todos_returns_seed_data(client: TestClient) -> None:
    res = client.get("/api/todos")
    assert res.status_code == 200
    todos = res.json()
    assert len(todos) >= 2
    assert {"id", "title"} <= todos[0].keys()


def test_create_todo(client: TestClient) -> None:
    res = client.post("/api/todos", json={"title": "Write tests"})
    assert res.status_code == 201
    assert res.json()["title"] == "Write tests"


def test_create_rejects_empty_title(client: TestClient) -> None:
    # pydantic validation -> 422 Unprocessable Entity, handled automatically.
    res = client.post("/api/todos", json={"title": ""})
    assert res.status_code == 422


def test_delete_todo(client: TestClient) -> None:
    created = client.post("/api/todos", json={"title": "Delete me"}).json()
    assert client.delete(f"/api/todos/{created['id']}").status_code == 204


def test_delete_missing_todo_returns_404(client: TestClient) -> None:
    assert client.delete("/api/todos/999999").status_code == 404


def test_frontend_is_served(client: TestClient) -> None:
    res = client.get("/")
    assert res.status_code == 200
    assert "text/html" in res.headers["content-type"]
