# Task Management REST API

A beginner-friendly, Dockerized Task Management REST API built with Python, FastAPI, PostgreSQL, SQLAlchemy, Pydantic, and Pytest. Users can create, view, update, and delete tasks, as well as check application health.

## Technologies Used

- **Python 3.12**
- **FastAPI** (REST API framework & automatic Swagger docs)
- **PostgreSQL** (Relational database)
- **SQLAlchemy** (ORM for database operations)
- **Pydantic** (Request validation and response serialization)
- **Pytest** (Automated testing)
- **Docker & Docker Compose** (Containerization and multi-service orchestration)
- **Git** (Version control)

## Project Folder Structure

```text
docker-task-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── crud.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_tasks.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Purpose | Success Status |
|---|---|---|---|
| `POST` | `/tasks` | Create a new task | `201 Created` |
| `GET` | `/tasks` | Get all tasks | `200 OK` |
| `GET` | `/tasks/{task_id}` | Get a task by ID | `200 OK` |
| `PUT` | `/tasks/{task_id}` | Update a task by ID | `200 OK` |
| `DELETE` | `/tasks/{task_id}` | Delete a task by ID | `204 No Content` |
| `GET` | `/health` | Check application and DB health | `200 OK` |

If a requested task ID does not exist, the API returns `404 Not Found`.

### Task Fields

- `id` (integer, auto-generated)
- `title` (string, required, 1–200 characters)
- `description` (string, optional)
- `status` (`"pending"` or `"completed"`, defaults to `"pending"`)
- `created_at` (timestamp, auto-generated)

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (includes Docker and Docker Compose)
- [Git](https://git-scm.com/)
- *(Optional, for running tests outside Docker)* Python 3.10+

## How to Run Using Docker

1. Open a terminal inside the `docker-task-api` folder:

   ```powershell
   cd docker-task-api
   ```

2. *(Optional)* Copy `.env.example` to `.env` if you want to customize database credentials:

   ```powershell
   Copy-Item .env.example .env
   ```

3. Build and start the FastAPI app and PostgreSQL database:

   ```powershell
   docker compose up --build
   ```

4. Open the API or Swagger UI in your browser:
   - **API Base URL:** `http://localhost:8000`
   - **Swagger Documentation:** `http://localhost:8000/docs`
   - **Health Check:** `http://localhost:8000/health`

5. To stop the containers:

   ```powershell
   docker compose down
   ```

## How to Run Tests

Tests use an isolated in-memory SQLite database via Pytest fixtures (`tests/conftest.py`), so they never modify your development PostgreSQL database.

### Option 1: Run tests inside the Docker container

With the containers running (or after building):

```powershell
docker compose run --rm api pytest -v
```

### Option 2: Run tests locally with a Python virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
```
