# Start / Stop Scripts

Scripts to build and run the `kanban-app` Docker container.

## Files

| Script | Platform |
|--------|----------|
| `start.ps1` / `stop.ps1` | Windows (PowerShell) |
| `start.sh` / `stop.sh` | macOS / Linux |

## Usage

From the project root:

```powershell
.\scripts\start.ps1   # build image, run container on port 8000
.\scripts\stop.ps1    # stop and remove container
```

```bash
./scripts/start.sh
./scripts/stop.sh
```

## Behavior

- Container name: `kanban-app`
- Port: `8000:8000`
- Loads root `.env` when present (for `OPENROUTER_API_KEY` and future env vars)
- Removes any existing `kanban-app` container before starting a new one
