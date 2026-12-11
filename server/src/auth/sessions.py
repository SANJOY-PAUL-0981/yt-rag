# Opaque, server-side sessions. Only a hash of the token is stored in MongoDB.
import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from bson import ObjectId
from fastapi import Request

from src.auth.db import get_db
from src.core.config import settings

COOKIE_NAME = "session"


def _hash_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def _now() -> datetime:
    return datetime.now(timezone.utc)


def token_from_request(request: Request) -> str | None:
    header = request.headers.get("authorization", "")
    if header.lower().startswith("bearer "):
        return header[7:].strip()
    return request.cookies.get(COOKIE_NAME)


def create_session(user_id: ObjectId) -> tuple[str, datetime]:
    token = secrets.token_urlsafe(32)
    now = _now()
    expires = now + timedelta(days=settings.SESSION_TTL_DAYS)

    get_db().sessions.insert_one(
        {
            "token_hash": _hash_token(token),
            "user_id": user_id,
            "created_at": now,
            "expires_at": expires,
        }
    )
    return token, expires


def get_session_user(token: str | None):
    if not token:
        return None

    db = get_db()
    session = db.sessions.find_one(
        {
            "token_hash": _hash_token(token),
            "expires_at": {"$gt": _now()},
        }
    )
    if not session:
        return None

    return db.users.find_one({"_id": session["user_id"]})


def delete_session(token: str | None) -> None:
    if not token:
        return
    get_db().sessions.delete_one({"token_hash": _hash_token(token)})
