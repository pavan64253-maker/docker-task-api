def test_health_check(client):
    """Health endpoint returns 200 and confirms database connectivity."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}


def test_create_task(client):
    """Creating a task returns 201 and the created task payload."""
    payload = {
        "title": "Learn FastAPI",
        "description": "Build a beginner-friendly REST API",
        "status": "pending",
    }
    response = client.post("/tasks", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Learn FastAPI"
    assert data["description"] == "Build a beginner-friendly REST API"
    assert data["status"] == "pending"
    assert "created_at" in data


def test_get_all_tasks(client):
    """Getting all tasks returns a list of created tasks."""
    client.post("/tasks", json={"title": "Task 1", "description": "First task"})
    client.post("/tasks", json={"title": "Task 2", "status": "completed"})

    response = client.get("/tasks")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Task 1"
    assert data[1]["title"] == "Task 2"
    assert data[1]["status"] == "completed"


def test_get_task_by_id(client):
    """Getting a task by ID returns the matching task."""
    create_response = client.post(
        "/tasks",
        json={"title": "Write tests", "description": "Add pytest test cases"},
    )
    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Write tests"
    assert data["description"] == "Add pytest test cases"
    assert data["status"] == "pending"


def test_update_task(client):
    """Updating a task modifies the requested fields and returns the updated task."""
    create_response = client.post(
        "/tasks",
        json={"title": "Old title", "description": "Old description"},
    )
    task_id = create_response.json()["id"]

    update_payload = {
        "title": "New title",
        "description": "Updated description",
        "status": "completed",
    }
    response = client.put(f"/tasks/{task_id}", json=update_payload)

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "New title"
    assert data["description"] == "Updated description"
    assert data["status"] == "completed"


def test_delete_task(client):
    """Deleting a task removes it so subsequent fetches return 404."""
    create_response = client.post("/tasks", json={"title": "Task to delete"})
    task_id = create_response.json()["id"]

    delete_response = client.delete(f"/tasks/{task_id}")
    assert delete_response.status_code == 204

    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404


def test_get_nonexistent_task_returns_404(client):
    """Fetching a task ID that does not exist returns 404."""
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task with id 999 not found"


def test_update_nonexistent_task_returns_404(client):
    """Updating a task ID that does not exist returns 404."""
    response = client.put("/tasks/999", json={"title": "Does not exist"})
    assert response.status_code == 404
    assert response.json()["detail"] == "Task with id 999 not found"


def test_delete_nonexistent_task_returns_404(client):
    """Deleting a task ID that does not exist returns 404."""
    response = client.delete("/tasks/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task with id 999 not found"
