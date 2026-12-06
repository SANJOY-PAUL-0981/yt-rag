from fastapi import APIRouter
from pydantic import BaseModel

from src.services.rag import rag

router = APIRouter()


class ChatRequest(BaseModel):
    msg: str
    video_id: str


@router.post("/send")
def chat(request: ChatRequest):
    return rag(request.msg, request.video_id)
