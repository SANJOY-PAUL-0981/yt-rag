# Shared MongoDB connection and index setup
from fastapi import HTTPException
from pymongo import MongoClient
from pymongo.errors import PyMongoError

from src.core.config import settings
from src.core.logger import logger

_client: MongoClient | None = None
_db = None
_indexes_ready = False


def get_db():
    """Return the database, connecting and creating indexes on first use."""
    global _client, _db, _indexes_ready

    if _db is None:
        try:
            _client = MongoClient(
                settings.MONGO_URL,
                serverSelectionTimeoutMS=5000,
                tz_aware=True,
            )
            _db = _client[settings.MONGO_DB_NAME]
            _client.admin.command("ping")
        except PyMongoError:
            logger.exception("MongoDB connection failed")
            _db = None
            raise HTTPException(
                status_code=503, detail="Authentication database unavailable"
            ) from None

    if not _indexes_ready:
        try:
            _db.users.create_index("email", unique=True, name="uniq_email")
            _db.sessions.create_index("token_hash", unique=True, name="uniq_token_hash")
            _db.sessions.create_index(
                "expires_at", expireAfterSeconds=0, name="ttl_expires_at"
            )
            _db.chats.create_index("user_id", unique=True, name="uniq_user_chat")
            _indexes_ready = True
        except PyMongoError:
            logger.exception("Failed to create database indexes")
            raise HTTPException(
                status_code=503, detail="Authentication database unavailable"
            ) from None

    return _db


def init_db() -> None:
    """Warm the connection at startup without crashing the app if Mongo is down."""
    try:
        get_db()
        logger.info("Database ready: %s", settings.MONGO_DB_NAME)
    except HTTPException:
        logger.warning("Database unavailable at startup; routes will retry on request")
