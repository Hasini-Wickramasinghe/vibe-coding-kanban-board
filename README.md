# Kanban App

Project Management MVP: Kanban board with AI chat sidebar.

## Prerequisites

- Docker
- Root `.env` file with `OPENROUTER_API_KEY` (required for AI features in later parts)

## Start

Windows:

```powershell
.\scripts\start.ps1
```

macOS / Linux:

```bash
chmod +x scripts/start.sh scripts/stop.sh
./scripts/start.sh
```

Open http://localhost:8000 — the Kanban board is served as a static Next.js export by FastAPI.

## Stop

Windows:

```powershell
.\scripts\stop.ps1
```

macOS / Linux:

```bash
./scripts/stop.sh
```

## API

- `GET /api/health` — returns `{ "status": "ok" }`

## Development

Backend tests (from `backend/`):

```bash
uv sync --extra dev
uv run pytest
```

See `docs/PLAN.md` for the full build plan.
