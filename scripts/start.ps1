$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not (Test-Path ".env")) {
    Write-Warning ".env not found in project root. Create it with OPENROUTER_API_KEY before AI features."
}

$existing = docker ps -aq -f name=^kanban-app$
if ($existing) {
    docker rm -f kanban-app | Out-Null
}

Write-Host "Building kanban-app image..."
docker build -t kanban-app .

Write-Host "Starting kanban-app container..."
$runArgs = @("run", "-d", "--name", "kanban-app", "-p", "8000:8000")
if (Test-Path ".env") {
    $runArgs += @("--env-file", ".env")
}
$runArgs += "kanban-app"
docker @runArgs

Write-Host "Kanban app running at http://localhost:8000"
