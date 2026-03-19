import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# Test for adding a task
def test_create_task():
    response = client.post("/tasks", json={"title": "Test Task", "description": "Test Description"})
    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"

# Test for getting all tasks
def test_get_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

# Test for deleting a task
def test_delete_task():
    # Add a task first
    create_response = client.post("/tasks", json={"title": "Task to Delete"})
    task_id = create_response.json()["id"]

    # Delete the task
    delete_response = client.delete(f"/tasks/{task_id}")
    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "Task deleted"

# Test for clearing all tasks
def test_clear_tasks():
    response = client.delete("/tasks/clear")
    assert response.status_code == 200
    assert response.json()["message"] == "All tasks cleared"