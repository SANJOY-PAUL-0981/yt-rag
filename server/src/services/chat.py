# One chat per user: MongoDB is the source of truth for the active video.
from datetime import datetime, timezone

from bson import ObjectId

from src.core.mongo import get_db


def get_chat(user_id: ObjectId):
    return get_db().chats.find_one({"user_id": user_id})


def set_chat(user_id: ObjectId, video_id: str, video_url: str) -> None:
    now = datetime.now(timezone.utc)
    get_db().chats.update_one(
        {"user_id": user_id},
        {
            "$set": {
                "user_id": user_id,
                "video_id": video_id,
                "video_url": video_url,
                "updated_at": now,
            },
            "$setOnInsert": {"created_at": now},
        },
        upsert=True,
    )


def clear_chat(user_id: ObjectId) -> None:
    get_db().chats.delete_one({"user_id": user_id})
