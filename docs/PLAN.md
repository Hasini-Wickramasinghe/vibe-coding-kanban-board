# Project Management MVP — Execution Plan

This document breaks the build into 10 parts. Each part has substeps (checkboxes), tests, and success criteria. The agent checks off items as they are completed. **Pause for user review after each part before continuing.**

## Confirmed decisions

| Topic | Decision |
|-------|----------|
| Architecture | Next.js static export served by FastAPI at `/`; all API/auth via backend |
| Auth | Simplest approach (HTTP-only session cookie, server-side session) |
| Database | Normalized SQLite: `users`, `boards`, `columns`, `tasks` tables — no JSON blob for the whole board |
| Columns | Fixed 5 columns per board; rename only (no add/remove) |
| Cards | Full CRUD + drag-and-drop persist via backend; AI can create/edit/move one or more cards |
| Docker | Single container named `kanban-app`; default port 8000 |
| AI | OpenRouter, model `openai/gpt-oss-20b:free`; key in root `.env` |
| Tests | Backend: pytest; Frontend: Vitest + Playwright; API integration tests against running Docker container |
| Scripts | `.ps1` for Windows, `.sh` for macOS/Linux in `scripts/` |

---

## Part 1: Plan

**Goal:** Document the plan and existing frontend so execution is clear and reviewable.

### Substeps

- [x] Enrich this document with detailed substeps, tests, and success criteria for all parts
- [x] Create `frontend/AGENTS.md` describing the existing frontend code
- [x] User reviews and approves this plan

### Tests

- N/A (documentation only)

### Success criteria

- [x] `docs/PLAN.md` covers all 10 parts with checklists, tests, and success criteria
- [x] `frontend/AGENTS.md` accurately describes the current frontend structure and behavior
- [x] User explicitly approves before Part 2 begins

---

## Part 2: Scaffolding

**Goal:** Docker infrastructure, FastAPI backend skeleton, start/stop scripts. Confirm hello-world static page and a working API call.

### Substeps

- [x] Create `backend/` FastAPI app with `uv` (`pyproject.toml`, minimal dependencies)
- [x] Add health endpoint: `GET /api/health` returns `{ "status": "ok" }`
- [x] Serve static HTML at `/` (placeholder page with link or script that calls `/api/health`)
- [x] Create `Dockerfile` (multi-stage: build placeholder/static assets, run with uv)
- [x] Container name: `kanban-app`; expose port 8000
- [x] Load `OPENROUTER_API_KEY` from root `.env` via env file (do not commit secrets)
- [x] Create `scripts/start.sh`, `scripts/stop.sh` (macOS/Linux)
- [x] Create `scripts/start.ps1`, `scripts/stop.ps1` (Windows)
- [x] Create `backend/AGENTS.md` describing backend layout
- [x] Create minimal root `README.md` with how to start/stop

### Tests

- [x] `pytest`: health endpoint returns 200 and expected JSON (TestClient, no Docker required)
- [x] Manual or script: `docker build` and `docker run` serves `/` and `/api/health`

### Success criteria

- [x] `./scripts/start.ps1` (or `.sh`) builds and runs `kanban-app` container
- [x] Browser at `http://localhost:8000/` shows placeholder page
- [x] `http://localhost:8000/api/health` returns `{ "status": "ok" }`
- [x] `./scripts/stop.ps1` (or `.sh`) stops and removes the container
- [ ] User reviews and approves before Part 3

---

## Part 3: Add Frontend

**Goal:** Build Next.js frontend as static export; FastAPI serves it at `/`. Kanban demo visible in Docker.

### Substeps

- [x] Configure `frontend/next.config.ts` with `output: 'export'` and `distDir` or asset prefix suitable for FastAPI static mount
- [x] Update Dockerfile: Node stage runs `npm ci && npm run build`; copy `out/` into backend static directory
- [x] FastAPI mounts static files at `/` with SPA fallback to `index.html` where needed
- [x] Verify all frontend assets (JS, CSS, fonts) load correctly from `/`
- [x] Update start scripts if build args or paths change

### Tests

- [x] Existing Vitest unit tests pass (`npm run test:unit`)
- [x] Existing Playwright e2e tests updated to target port 8000 (or configurable base URL) and pass against Docker-served app
- [x] Manual: Kanban board renders with 5 columns and sample cards at `http://localhost:8000/`

### Success criteria

- [x] Full Kanban demo (rename, add, delete, drag-drop) works when served from Docker at `/`
- [x] All existing frontend unit tests pass
- [x] Playwright e2e tests pass against the Docker-served app
- [ ] User reviews and approves before Part 4

---

## Part 4: Fake User Sign In

**Goal:** Unauthenticated users see a login page. Credentials `user` / `password` grant access to the Kanban. Logout returns to login.

### Substeps

- [x] Backend: `POST /api/auth/login` accepts username/password; returns session cookie on success
- [x] Backend: `POST /api/auth/logout` clears session
- [x] Backend: `GET /api/auth/me` returns current user or 401
- [x] Backend: protect Kanban routes (placeholder or future board endpoints) with session middleware
- [x] Seed hardcoded user `user` / `password` in database on first run (or in-memory for now if DB not yet wired — prefer DB seed in Part 6 alignment)
- [x] Frontend: login page at `/` when unauthenticated (or dedicated `/login` with redirect)
- [x] Frontend: store session via cookie (no manual token handling in JS if HTTP-only)
- [x] Frontend: logout button in header; redirects to login
- [x] Frontend: Kanban only visible when authenticated

### Tests

- [x] pytest: login with valid credentials returns 200 and sets cookie
- [x] pytest: login with invalid credentials returns 401
- [x] pytest: protected endpoint returns 401 without session
- [x] pytest: logout clears session
- [x] Vitest: login form renders, shows error on bad credentials (mock fetch)
- [x] Vitest: authenticated state shows Kanban
- [x] Playwright: full login → see board → logout → see login flow

### Success criteria

- [x] Visiting `/` without session shows login form
- [x] `user` / `password` logs in and shows Kanban
- [x] Logout works and blocks Kanban access
- [x] All auth unit and e2e tests pass
- [ ] User reviews and approves before Part 5

---

## Part 5: Database Modeling

**Goal:** Propose and document a normalized SQLite schema. Get user sign-off before implementing API in Part 6.

### Substeps

- [ ] Create `docs/DATABASE.md` with schema description and rationale
- [ ] Create `docs/schema.json` (or equivalent) documenting tables, columns, types, and relationships
- [ ] Define tables:
  - `users` — id, username, password_hash, created_at
  - `boards` — id, user_id (FK), name, created_at (one board per user for MVP)
  - `columns` — id, board_id (FK), title, position (fixed 5 per board)
  - `tasks` — id, column_id (FK), title, details, position, created_at, updated_at
- [ ] Document seed data: default 5 columns and sample tasks matching current `initialData`
- [ ] Document migration/creation approach: create DB file if missing, run schema on startup
- [ ] **Pause for user sign-off on schema**

### Tests

- N/A (documentation and approval gate)

### Success criteria

- [ ] `docs/DATABASE.md` and schema artifact are complete and readable
- [ ] Schema is normalized (no whole-board JSON blob)
- [ ] User explicitly approves schema before Part 6 begins

---

## Part 6: Backend

**Goal:** API routes to read and mutate the Kanban for the authenticated user. SQLite created automatically if missing.

### Substeps

- [ ] Implement SQLAlchemy (or sqlite3) models matching approved schema
- [ ] DB init on startup: create file and tables if not exist; seed default user, board, columns, tasks
- [ ] `GET /api/board` — return full board for current user (columns + tasks in frontend-compatible shape)
- [ ] `PATCH /api/board/columns/{id}` — rename column (title only)
- [ ] `POST /api/board/tasks` — create task in a column
- [ ] `PATCH /api/board/tasks/{id}` — update task title/details
- [ ] `DELETE /api/board/tasks/{id}` — delete task
- [ ] `POST /api/board/tasks/{id}/move` — move/reorder task (column_id + position)
- [ ] All routes require authenticated session
- [ ] Update `backend/AGENTS.md`

### Tests

- [ ] pytest unit tests for each endpoint (TestClient + temp SQLite DB)
- [ ] pytest: unauthorized requests return 401
- [ ] pytest: move task updates column and position correctly
- [ ] pytest: DB file created on first run with seed data

### Success criteria

- [ ] All board CRUD operations work via API for logged-in user
- [ ] Each user gets their own board (schema supports it; MVP uses one seeded user)
- [ ] pytest suite passes with good coverage of routes
- [ ] User reviews and approves before Part 7

---

## Part 7: Frontend + Backend

**Goal:** Frontend uses backend API; Kanban state persists across refresh and sessions.

### Substeps

- [ ] Create `frontend/src/lib/api.ts` — fetch helpers with credentials (cookies)
- [ ] Replace in-memory `initialData` with load from `GET /api/board` on mount
- [ ] Wire rename column → `PATCH /api/board/columns/{id}`
- [ ] Wire add card → `POST /api/board/tasks`
- [ ] Wire delete card → `DELETE /api/board/tasks/{id}`
- [ ] Wire drag-and-drop → `POST /api/board/tasks/{id}/move`
- [ ] Add loading and error states (minimal UI)
- [ ] Optimistic updates optional; prefer simple: update UI after API success
- [ ] Update Playwright tests for auth + persistence (login, change board, refresh, data remains)

### Tests

- [ ] Vitest: API helpers mocked; board loads and mutations call correct endpoints
- [ ] Vitest: KanbanBoard integration with mocked API
- [ ] Playwright: login, add card, refresh page, card still present
- [ ] Playwright: drag card, refresh, card in new column
- [ ] Docker integration tests (pytest): against running `kanban-app`:
  - login → get board → create task → move task → verify state

### Success criteria

- [ ] All Kanban operations persist after page refresh
- [ ] Frontend and backend tests pass
- [ ] Docker integration test suite passes
- [ ] User reviews and approves before Part 8

---

## Part 8: AI Connectivity

**Goal:** Backend can call OpenRouter. Simple connectivity test proves the pipeline works.

### Substeps

- [ ] Add OpenAI-compatible client pointed at OpenRouter base URL
- [ ] Read `OPENROUTER_API_KEY` from environment
- [ ] `POST /api/ai/test` (or internal test only) sends "What is 2+2?" and returns AI response
- [ ] Model: `openai/gpt-oss-20b:free`
- [ ] Handle API errors gracefully (missing key, rate limit, timeout)

### Tests

- [ ] pytest: mock OpenRouter response; endpoint returns expected shape
- [ ] pytest (optional live, skipped in CI): real call if `OPENROUTER_API_KEY` set; response contains "4"
- [ ] Docker integration: health + AI test endpoint returns 200 with mocked or live key

### Success criteria

- [ ] Backend successfully calls OpenRouter when key is present
- [ ] Test proves "2+2" style prompt works
- [ ] User reviews and approves before Part 9

---

## Part 9: AI + Kanban Context

**Goal:** Chat endpoint sends Kanban state + user message + conversation history to AI. AI returns structured output: reply text + optional board updates.

### Substeps

- [ ] Define Pydantic models for structured output, e.g.:
  - `message`: string (reply to user)
  - `board_update`: optional object with create/update/move/delete operations
- [ ] `POST /api/ai/chat` — body: `{ "message": string, "history": [...] }`
- [ ] Include current board JSON (from DB) in system or user context
- [ ] Apply `board_update` to database when present; return updated board in response
- [ ] Support multiple card operations in one response (create/edit/move several cards)
- [ ] Validate AI output; reject malformed updates with safe error message

### Tests

- [ ] pytest: mocked AI returns structured create-card update; DB reflects new task
- [ ] pytest: mocked AI returns move operations; positions updated
- [ ] pytest: mocked AI returns message only; board unchanged
- [ ] pytest: invalid structured output handled without crash
- [ ] Docker integration: chat endpoint with mocked AI applies board change

### Success criteria

- [ ] AI receives board context and conversation history
- [ ] Structured output can create, edit, and move one or more cards
- [ ] Board state in DB matches applied updates
- [ ] User reviews and approves before Part 10

---

## Part 10: AI Chat Sidebar

**Goal:** Sidebar UI for AI chat. When AI updates the board, UI refreshes automatically.

### Substeps

- [ ] Add `ChatSidebar` component — collapsible right panel, matches Kanban color scheme
- [ ] Message list (user + assistant), input field, send button
- [ ] Call `POST /api/ai/chat` with history; append responses to UI
- [ ] On response with board update, refetch board (or apply returned board) so Kanban refreshes
- [ ] Loading indicator while AI responds
- [ ] Keep layout simple: board + sidebar on desktop; sidebar collapsible
- [ ] Update `frontend/AGENTS.md` with chat components

### Tests

- [ ] Vitest: sidebar renders, sends message, displays reply
- [ ] Vitest: board refetch triggered when response includes update
- [ ] Playwright: login, open chat, send message, see response
- [ ] Playwright: ask AI (or mock) to create card; card appears on board without manual refresh
- [ ] Docker integration: end-to-end chat flow with mocked AI

### Success criteria

- [ ] Chat sidebar functional and styled consistently with Kanban
- [ ] AI-driven board updates visible immediately on the board
- [ ] Full test suite passes (unit, e2e, Docker integration)
- [ ] User reviews and approves — MVP complete

---

## Appendix: File layout (target)

```
pm/
  AGENTS.md
  .env                          # OPENROUTER_API_KEY (not committed)
  Dockerfile
  README.md
  backend/
    AGENTS.md
    pyproject.toml
    app/
      main.py
      auth.py
      board.py
      ai.py
      db/
        models.py
        init.py
    tests/
  frontend/
    AGENTS.md
    src/
      app/
      components/
      lib/
    tests/
  scripts/
    start.sh / stop.sh
    start.ps1 / stop.ps1
  docs/
    PLAN.md
    DATABASE.md
    schema.json
```
