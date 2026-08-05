# Kanban Studio

## Run locally (standalone)

```bash
npm install
npm run dev        # http://localhost:3000
npm run test:unit  # Vitest
```

Static export (for FastAPI / Docker):

```bash
npm run build      # outputs to frontend/out/
```

## E2e tests (Docker)

E2e tests target the Docker-served app on port 8000. Start the container first:

```powershell
# from project root
.\scripts\start.ps1
```

```bash
# from frontend/
npm run test:e2e
```

Optional: set `PLAYWRIGHT_BASE_URL` to override the default `http://127.0.0.1:8000`.
