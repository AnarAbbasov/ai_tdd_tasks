from app.domain.service import TaskService
from app.main import task_service
from fastapi.testclient import TestClient
from app.main import app

def setup_function():
    task_service._tasks = []




def test_list_tasks_returns_all_created_tasks():
    service = TaskService()
    service.create_task("A")
    service.create_task("B")

    tasks = service.list_tasks()

    assert len(tasks) == 2
    assert tasks[0].title == "A"
    assert tasks[1].title == "B"


def test_complete_task_marks_task_as_completed():
    service = TaskService()
    task = service.create_task("Test")

    updated = service.complete_task(task.id)

    assert updated.completed is True

def test_delete_task_removes_task():
    service = TaskService()
    task = service.create_task("Delete me")

    service.delete_task(task.id)

    assert len(service.list_tasks()) == 0



client = TestClient(app)

def test_create_task_via_api():
    res = client.post("/tasks", json={"title": "API Task"})
    assert res.status_code == 201
    assert res.json()["title"] == "API Task"


def test_list_tasks_via_api():
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B"})

    res = client.get("/tasks")

    assert res.status_code == 200
    data = res.json()
    assert len(data) == 2

def test_complete_task_via_api():
    task = client.post("/tasks", json={"title": "Test"}).json()

    res = client.put(f"/tasks/{task['id']}/complete")

    assert res.status_code == 200
    assert res.json()["completed"] is True

def test_delete_task_via_api():
    task = client.post("/tasks", json={"title": "Delete me"}).json()

    res = client.delete(f"/tasks/{task['id']}")

    assert res.status_code == 204