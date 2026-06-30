# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
```

## Commands

| Task | Command |
|------|---------|
| Run dev server | `uvicorn app.main:app --reload` |
| Run all tests | `pytest` |
| Run a single test | `pytest tests/test_items.py::test_health` |
| Lint | `ruff check .` |
| Format | `ruff format .` |

API docs are served automatically at `http://localhost:8000/docs` when the server is running.

## Architecture

```
app/
  main.py          # FastAPI app instance, router registration, /health endpoint
  routers/         # One file per resource group; each exports an APIRouter
  schemas/         # Pydantic request/response models (no DB logic)
  models/          # SQLAlchemy or other ORM models go here (empty by default)
tests/
  test_*.py        # Use FastAPI's TestClient (sync); no async test setup needed
```

**Request flow:** `main.py` mounts routers → router handler validates input via a schema → calls business/data logic → returns a schema.

Schemas in `schemas/` are the API contract. Keep them separate from ORM models in `models/` so the API shape can evolve independently of the persistence layer.

The in-memory `_db` dict in `routers/items.py` is a placeholder — replace with a real database (SQLAlchemy + Alembic is the standard choice) when persistence is needed.
