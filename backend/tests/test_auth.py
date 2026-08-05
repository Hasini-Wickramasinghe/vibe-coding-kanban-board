from fastapi.testclient import TestClient

from app.auth import COOKIE_NAME, sessions
from app.main import app

client = TestClient(app)


def setup_function() -> None:
    sessions.clear()


def test_login_success() -> None:
    response = client.post(
        "/api/auth/login",
        json={"username": "user", "password": "password"},
    )
    assert response.status_code == 200
    assert response.json() == {"username": "user"}
    assert COOKIE_NAME in response.cookies


def test_login_invalid_credentials() -> None:
    response = client.post(
        "/api/auth/login",
        json={"username": "user", "password": "wrong"},
    )
    assert response.status_code == 401


def test_me_requires_session() -> None:
    response = client.get("/api/auth/me")
    assert response.status_code == 401


def test_me_with_session() -> None:
    login = client.post(
        "/api/auth/login",
        json={"username": "user", "password": "password"},
    )
    response = client.get("/api/auth/me", cookies=login.cookies)
    assert response.status_code == 200
    assert response.json() == {"username": "user"}


def test_board_requires_session() -> None:
    response = client.get("/api/board")
    assert response.status_code == 401


def test_logout_clears_session() -> None:
    login = client.post(
        "/api/auth/login",
        json={"username": "user", "password": "password"},
    )
    logout = client.post("/api/auth/logout", cookies=login.cookies)
    assert logout.status_code == 200
    me = client.get("/api/auth/me", cookies=login.cookies)
    assert me.status_code == 401
