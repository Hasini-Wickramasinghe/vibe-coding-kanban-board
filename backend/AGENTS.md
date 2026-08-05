# Backend

FastAPI application served in Docker. Serves static frontend at `/` and JSON API under `/api/`.

## Layout

```
backend/
  app/
    main.py       # FastAPI app, routes, static file serving
  static/
    .gitkeep      # Populated by Next.js export (local build or Docker)
  tests/
    test_health.py
  pyproject.toml  # uv-managed dependencies
```

## Run locally (without Docker)

From `backend/`:

```bash
uv sync --extra dev
uv run uvicorn app.main:app --reload --port 8000
```

## Tests

```bash
uv sync --extra dev
uv run pytest
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/health` | Health check, returns `{ "status": "ok" }` |
| POST | `/api/auth/login` | Login with `{ username, password }`; sets session cookie |
| POST | `/api/auth/logout` | Clears session cookie |
| GET | `/api/auth/me` | Returns `{ username }` or 401 |
| GET | `/api/board` | Protected placeholder; returns 401 without session |
| GET | `/` | Serves Next.js static export from `static/` |

Sessions are in-memory for now (Part 4). Hardcoded user: `user` / `password`.

## Docker

Built from the repo root `Dockerfile`. Container name: `kanban-app`, port 8000.

Environment variables loaded from root `.env` at container start (via start scripts).
