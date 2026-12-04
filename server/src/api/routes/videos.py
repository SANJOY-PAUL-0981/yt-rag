from fastapi import APIRouter
from pydantic import BaseModel

from src.ingestion.transcript import get_transcript

router = APIRouter()


class TranscriptRequest(BaseModel):
    url: str


@router.post("/transcript")
def transcript(request: TranscriptRequest):
    return get_transcript(request.url)
