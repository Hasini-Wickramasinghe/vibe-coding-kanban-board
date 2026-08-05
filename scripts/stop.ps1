$ErrorActionPreference = "Stop"

Write-Host "Stopping kanban-app container..."
$existing = docker ps -aq -f name=^kanban-app$
if ($existing) {
    docker stop kanban-app | Out-Null
    docker rm kanban-app | Out-Null
}

Write-Host "kanban-app stopped."
