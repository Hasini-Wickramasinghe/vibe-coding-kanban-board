from pathlib import Path

from fastapi import APIRouter, Depends, FastAPI
from fastapi.staticfiles import StaticFiles

from app.auth import get_current_user, router as auth_router

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"

app = FastAPI(title="Kanban App")
board_router = APIRouter(prefix="/api/board", tags=["board"])


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@board_router.get("")
def get_board(user: str = Depends(get_current_user)) -> dict[str, str]:
    return {"username": user, "status": "ok"}


app.include_router(auth_router)
app.include_router(board_router)

if STATIC_DIR.is_dir() and (STATIC_DIR / "index.html").is_file():
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="frontend")
