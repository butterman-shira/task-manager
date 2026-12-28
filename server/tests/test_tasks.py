import pytest

from app.security import create_token


def headers_for(role):
    token = create_token({"id": 1, "username": "tester", "role": role})
    return {"Authorization": f"Bearer {token}"}


ADMIN = headers_for("admin")
VIEWER = headers_for("viewer")


@pytest.fixture
def project_id(client):
    response = client.post("/projects", json={"name": "פרויקט בדיקה"}, headers=ADMIN)
    return response.json()["id"]


def test_request_without_token_is_rejected(client):
    assert client.get("/tasks").status_code == 401


def test_admin_creates_task(client, project_id):
    task = {"project_id": project_id, "title": "משימה חדשה"}
    response = client.post("/tasks", json=task, headers=ADMIN)

    assert response.status_code == 201
    assert response.json()["status"] == "open"


def test_viewer_cannot_create_task(client, project_id):
    task = {"project_id": project_id, "title": "משימה חדשה"}
    response = client.post("/tasks", json=task, headers=VIEWER)

    assert response.status_code == 403


def test_admin_updates_task(client, project_id):
    task = {"project_id": project_id, "title": "כותרת ישנה"}
    task_id = client.post("/tasks", json=task, headers=ADMIN).json()["id"]

    response = client.put(f"/tasks/{task_id}", json={"title": "כותרת חדשה"}, headers=ADMIN)

    assert response.status_code == 200
    assert response.json()["title"] == "כותרת חדשה"


def test_filter_by_priority(client, project_id):
    for title, priority in [("דחופה", "high"), ("רגילה", "low")]:
        task = {"project_id": project_id, "title": title, "priority": priority}
        client.post("/tasks", json=task, headers=ADMIN)

    response = client.get("/tasks", params={"priority": "high"}, headers=ADMIN)

    assert [task["title"] for task in response.json()] == ["דחופה"]