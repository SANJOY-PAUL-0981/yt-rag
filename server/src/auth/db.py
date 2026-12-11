# Backwards-compatible import path for the shared database helpers.
from src.core.mongo import get_db, init_db

__all__ = ["get_db", "init_db"]
