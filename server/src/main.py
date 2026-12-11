import os
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.api.routes.videos import router as videos_router
from src.api.routes.chat import router as chat_router
from src.auth.db import init_db
from src.auth.routes import router as auth_router
from src.core import logger

port = os.getenv("PORT", "8000")


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    logger.info(f"Server starting at http://localhost:{port}")
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(videos_router)
app.include_router(chat_router)
app.include_router(auth_router)
