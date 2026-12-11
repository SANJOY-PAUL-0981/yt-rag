from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from src.auth.dependencies import get_current_user
from src.schemas.auth import UserOut
from src.services.chat import set_chat
from src.services.ingestion import ingest_video

router = APIRouter()


class TranscriptRequest(BaseModel):
    url: str


@router.post("/ingest_video")
def ingest(request: TranscriptRequest, user: UserOut = Depends(get_current_user)):
    result = ingest_video(request.url, user.id)
    if not result["ok"]:
        raise HTTPException(status_code=502, detail="Could not ingest video")

    video_id = result["video_id"]
    set_chat(ObjectId(user.id), video_id, request.url)
    return {
        "message": "Transcription generated",
        "chunks": result["chunks"],
        "video_id": video_id,
    }
