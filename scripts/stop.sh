#!/usr/bin/env bash
set -euo pipefail

echo "Stopping kanban-app container..."
docker stop kanban-app 2>/dev/null || true
docker rm kanban-app 2>/dev/null || true

echo "kanban-app stopped."
