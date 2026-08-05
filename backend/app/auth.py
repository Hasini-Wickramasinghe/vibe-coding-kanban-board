import secrets

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel

VALID_USERNAME = "user"
VALID_PASSWORD = "password"
COOKIE_NAME = "session_id"

# In-memory sessions until Part 6 adds SQLite.
sessions: dict[str, str] = {}

router = APIRouter(prefix="/api/auth", tags=["auth"])


class LoginRequest(BaseModel):
    username: str
    password: str


def get_current_user(request: Request) -> str:
    session_id = request.cookies.get(COOKIE_NAME)
    if not session_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    username = sessions.get(session_id)
    if not username:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return username


@router.post("/login")
def login(body: LoginRequest, response: Response) -> dict[str, str]:
    if body.username != VALID_USERNAME or body.password != VALID_PASSWORD:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    session_id = secrets.token_urlsafe(32)
    sessions[session_id] = body.username
    response.set_cookie(
        key=COOKIE_NAME,
        value=session_id,
        httponly=True,
        samesite="lax",
        path="/",
    )
    return {"username": body.username}


@router.post("/logout")
def logout(request: Request, response: Response) -> dict[str, bool]:
    session_id = request.cookies.get(COOKIE_NAME)
    if session_id:
        sessions.pop(session_id, None)
    response.delete_cookie(COOKIE_NAME, path="/")
    return {"ok": True}


@router.get("/me")
def me(user: str = Depends(get_current_user)) -> dict[str, str]:
    return {"username": user}
