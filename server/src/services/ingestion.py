# Coordinates transcript extraction, chunking, embedding and storage
import re

from src.core import logger
from src.ingestion.chunker import chunk_transcript
from src.ingestion.embeddings import embed_texts, embedding_dimension
from src.ingestion.transcript import get_transcript
from src.vectorstore import qdrant

COLLECTION_NAME = qdrant.COLLECTION_NAME


def _video_id(url):
    match = re.search(r"(?:v=|youtu\.be/|/shorts/|/embed/)([\w-]{11})", url)
    return match.group(1) if match else url


def ingest_video(url, user_id):
    """Ingest a video as the user's single chat, replacing any previous one."""
    video_id = _video_id(url)
    result = {"ok": False, "chunks": 0, "video_id": video_id}

    try:
        client = qdrant.get_client()
        if qdrant.video_exists(client, video_id, user_id, COLLECTION_NAME):
            logger.info("Video %s already ingested for user %s", video_id, user_id)
            result["ok"] = True
            return result

        response = get_transcript(url)
        if not response.get("success"):
            logger.error("Transcript failed for %s: %s", url, response.get("error"))
            return result

        segments = response.get("transcript") or []
        if not segments:
            logger.warning("No transcript segments for %s", url)
            return result

        chunks = chunk_transcript(segments)
        vectors = embed_texts([chunk["text"] for chunk in chunks])

        qdrant.ensure_collection(client, embedding_dimension(), COLLECTION_NAME)
        # One chat per user: drop chunks from the previous video before storing.
        qdrant.delete_user_chunks(client, user_id, COLLECTION_NAME)
        qdrant.upsert_chunks(client, video_id, chunks, vectors, user_id, COLLECTION_NAME)

        result["ok"] = True
        result["chunks"] = len(chunks)
        return result
    except Exception:
        logger.exception("Ingestion failed for %s", url)
        return result
