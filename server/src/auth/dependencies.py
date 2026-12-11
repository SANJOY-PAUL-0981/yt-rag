# Ready-to-use guard for protecting routes later. Not applied to existing APIs yet.
from fastapi import HTTPException, Request

from src.auth import sessions
from src.schemas.auth import UserOut


def get_current_user(request: Request) -> UserOut:
    user = sessions.get_session_user(sessions.token_from_request(request))
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return UserOut(id=str(user["_id"]), email=user["email"])
