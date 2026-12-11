from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from src.auth.dependencies import get_current_user
from src.schemas.auth import UserOut
from src.services.chat import get_chat
from src.services.rag import rag

router = APIRouter()


class ChatRequest(BaseModel):
    msg: str
    video_id: str | None = None


@router.post("/send")
def chat(request: ChatRequest, user: UserOut = Depends(get_current_user)):
    chat_doc = get_chat(ObjectId(user.id))
    if not chat_doc:
        raise HTTPException(
            status_code=404, detail="No active chat. Ingest a video first."
        )
    if request.video_id and request.video_id != chat_doc["video_id"]:
        raise HTTPException(status_code=404, detail="No active chat for that video")

    return rag(request.msg, chat_doc["video_id"], user.id)
