#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [[ ! -f .env ]]; then
  echo "Warning: .env not found in project root. Create it with OPENROUTER_API_KEY before AI features."
fi

docker rm -f kanban-app 2>/dev/null || true

echo "Building kanban-app image..."
docker build -t kanban-app .

echo "Starting kanban-app container..."
if [[ -f .env ]]; then
  docker run -d \
    --name kanban-app \
    -p 8000:8000 \
    --env-file .env \
    kanban-app
else
  docker run -d \
    --name kanban-app \
    -p 8000:8000 \
    kanban-app
fi

echo "Kanban app running at http://localhost:8000"
