# Task Tracker API

> A clean, documented REST API for managing tasks — built with Python and FastAPI. Demonstrates CRUD endpoints, Pydantic validation, SQLite persistence, JWT authentication, and OpenAPI documentation.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

**[View Live API Docs →](https://DAILY19.github.io/task-tracker-api)** *(OpenAPI / Swagger UI)*

---

## The Problem

Most REST API tutorials skip the production details: input validation, auth, error handling, and database migrations. This project is a complete working example you can fork and extend — covering all of those pieces with readable code and clear docs.

---

## Features

- **Full CRUD** — create, read, update, delete tasks and task lists
- **JWT authentication** — register/login endpoints; protected routes require `Bearer` token
- **Pydantic validation** — request bodies are validated with descriptive error messages; invalid input never reaches the database
- **SQLite + SQLAlchemy** — lightweight, zero-config database with a real ORM (easy to swap for PostgreSQL)
- **Alembic migrations** — database schema changes are versioned and repeatable
- **Auto-generated docs** — FastAPI generates Swagger UI (`/docs`) and ReDoc (`/redoc`) from the route definitions
- **Pytest suite** — endpoint tests with an in-memory test database; run `pytest` to verify everything works

---

## Quick Start

```bash
# 1. Clone and set up environment
git clone https://github.com/DAILY19/task-tracker-api.git
cd task-tracker-api
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set environment variables
cp .env.example .env
# Edit .env: set SECRET_KEY to a long random string

# 4. Run database migrations
alembic upgrade head

# 5. Start the server
uvicorn app.main:app --reload
# → http://localhost:8000
# → http://localhost:8000/docs  (Swagger UI)
```

---

## API Reference

### Auth

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/auth/register` | Create a new user account |
| `POST` | `/auth/login` | Get a JWT access token |

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/tasks` | List all tasks for the authenticated user |
| `POST` | `/tasks` | Create a new task |
| `GET` | `/tasks/{id}` | Get a single task |
| `PATCH` | `/tasks/{id}` | Update task fields |
| `DELETE` | `/tasks/{id}` | Delete a task |

### Request Example

```http
POST /tasks
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "Write unit tests",
  "description": "Cover all CRUD endpoints",
  "priority": "high",
  "due_date": "2026-05-10"
}
```

### Response Example

```json
{
  "id": 42,
  "title": "Write unit tests",
  "description": "Cover all CRUD endpoints",
  "priority": "high",
  "status": "todo",
  "due_date": "2026-05-10",
  "created_at": "2026-05-04T12:00:00Z",
  "owner_id": 7
}
```

---

## Project Structure

```
task-tracker-api/
├── app/
│   ├── main.py           # FastAPI app factory, router registration
│   ├── auth.py           # JWT creation, password hashing (bcrypt)
│   ├── database.py       # SQLAlchemy engine + session factory
│   ├── models.py         # ORM table definitions (User, Task)
│   ├── schemas.py        # Pydantic request/response models
│   └── routers/
│       ├── auth.py       # /auth/register, /auth/login
│       └── tasks.py      # /tasks CRUD routes
├── tests/
│   ├── conftest.py       # In-memory SQLite test DB fixture
│   └── test_tasks.py     # Endpoint tests
├── alembic/              # Database migration scripts
│   └── versions/
├── .env.example          # Environment variable template
├── requirements.txt
└── README.md
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | [FastAPI](https://fastapi.tiangolo.com/) 0.115 |
| Validation | [Pydantic](https://docs.pydantic.dev/) v2 |
| ORM | [SQLAlchemy](https://www.sqlalchemy.org/) 2.0 |
| Migrations | [Alembic](https://alembic.sqlalchemy.org/) |
| Auth | [python-jose](https://github.com/mpdavis/python-jose) (JWT) + [passlib](https://passlib.readthedocs.io/) (bcrypt) |
| Server | [Uvicorn](https://www.uvicorn.org/) (ASGI) |
| Testing | [pytest](https://pytest.org/) + [httpx](https://www.python-httpx.org/) |
| Database | SQLite (dev) — swap connection string for PostgreSQL in prod |

---

## Running Tests

```bash
pytest -v
```

All tests use an isolated in-memory SQLite database so they never touch production data.

---

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `SECRET_KEY` | Yes | Random string for JWT signing (min 32 chars) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | No | Token TTL in minutes (default: 30) |
| `DATABASE_URL` | No | SQLAlchemy connection string (default: `sqlite:///./tasks.db`) |

---

## Challenges & Solutions

**Challenge:** Preventing one user from reading or modifying another user's tasks.  
**Solution:** Every query in `routers/tasks.py` filters by `owner_id == current_user.id`, extracted from the validated JWT on every protected request. No task is returned or mutated without the ownership check.

**Challenge:** Test isolation — tests shouldn't share state or pollute each other.  
**Solution:** Used a `conftest.py` fixture that creates a fresh in-memory SQLite database per test session, injects it via FastAPI's dependency override, and drops it after the session ends.

---

## License

MIT — see [LICENSE](LICENSE) for details.
