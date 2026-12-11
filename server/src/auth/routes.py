# Auth endpoints: signup, login, logout, and session check
from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Request, Response, status
from pymongo.errors import DuplicateKeyError

from src.auth import passwords, sessions
from src.auth.db import get_db
from src.core.config import settings
from src.schemas.auth import (
    LoginRequest,
    LoginResponse,
    MessageResponse,
    SignupRequest,
    SignupResponse,
    UserOut,
)

router = APIRouter(prefix="/auth", tags=["auth"])


def _user_out(user) -> UserOut:
    return UserOut(id=str(user["_id"]), email=user["email"])


def _set_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key=sessions.COOKIE_NAME,
        value=token,
        httponly=True,
        secure=settings.AUTH_COOKIE_SECURE,
        samesite=settings.AUTH_COOKIE_SAMESITE,
        max_age=settings.SESSION_TTL_DAYS * 24 * 60 * 60,
        path="/",
    )


@router.post(
    "/signup", status_code=status.HTTP_201_CREATED, response_model=SignupResponse
)
def signup(payload: SignupRequest, response: Response):
    db = get_db()
    email = str(payload.email).lower()

    if db.users.find_one({"email": email}):
        raise HTTPException(status_code=409, detail="Email already registered")

    try:
        result = db.users.insert_one(
            {
                "email": email,
                "password_hash": passwords.hash_password(payload.password),
                "created_at": datetime.now(timezone.utc),
            }
        )
    except DuplicateKeyError:
        raise HTTPException(
            status_code=409, detail="Email already registered"
        ) from None

    # Auto-login: the frontend can take the user straight to the app.
    token, expires = sessions.create_session(result.inserted_id)
    _set_cookie(response, token)

    return SignupResponse(
        message="Account created.",
        user=UserOut(id=str(result.inserted_id), email=email),
        expires_at=expires,
        access_token=token,
    )


@router.post("/login", response_model=LoginResponse)
def login(payload: LoginRequest, response: Response):
    user = get_db().users.find_one({"email": str(payload.email).lower()})

    if user is None or not passwords.verify_password(
        payload.password, user.get("password_hash")
    ):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token, expires = sessions.create_session(user["_id"])
    _set_cookie(response, token)

    return LoginResponse(
        message="Logged in",
        user=_user_out(user),
        expires_at=expires,
        access_token=token,
    )


@router.post("/logout", response_model=MessageResponse)
def logout(request: Request, response: Response):
    sessions.delete_session(sessions.token_from_request(request))
    response.delete_cookie(
        sessions.COOKIE_NAME,
        path="/",
        secure=settings.AUTH_COOKIE_SECURE,
        samesite=settings.AUTH_COOKIE_SAMESITE,
    )
    return MessageResponse(message="Logged out")


@router.get("/me", response_model=UserOut)
def me(request: Request):
    user = sessions.get_session_user(sessions.token_from_request(request))
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return _user_out(user)
