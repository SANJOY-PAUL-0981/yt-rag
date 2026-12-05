from fastapi import APIRouter
from pydantic import BaseModel

from src.ingestion.transcript import get_transcript

router = APIRouter()


class TranscriptRequest(BaseModel):
    url: str


@router.post("/transcript")
def transcript(request: TranscriptRequest):
    data = get_transcript(request.url)
    return {
        "message": "Transcription generated",
        "data": data
    }
