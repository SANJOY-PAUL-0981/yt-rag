import os
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.api.routes.videos import router as videos_router
from src.core import logger

port = os.getenv("PORT", "8000")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"Server starting at http://localhost:{port}")
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(videos_router)
