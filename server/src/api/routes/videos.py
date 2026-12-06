from fastapi import APIRouter
from pydantic import BaseModel

from src.services.ingestion import ingest_video

router = APIRouter()


class TranscriptRequest(BaseModel):
    url: str


@router.post("/ingest_video")
def ingest(request: TranscriptRequest):
    ingestion_chunks = ingest_video(request.url)
    return {
        "message": "Transcription generated",
        "chunks": ingestion_chunks
    }
