# Coordinates similarity search and context retrieval, scoped to one user's chat
from src.core.config import settings
from src.core.logger import logger
from src.ingestion.embeddings import embed_texts
from src.vectorstore import qdrant

COLLECTION_NAME = qdrant.COLLECTION_NAME


def retrieve(question: str, video_id: str, user_id: str, top_k: int = settings.TOP_K):
    if not video_id or not user_id:
        logger.error("retrieve called without a video_id or user_id")
        return []

    try:
        query_vector = embed_texts([question])[0]
        client = qdrant.get_client()

        results = qdrant.search(
            client, query_vector, top_k, video_id, user_id, COLLECTION_NAME
        )

        retrieved_chunks = []
        for result in results:
            payload = result.payload or {}
            retrieved_chunks.append({
                "text": payload.get("text", ""),
                "start": payload.get("start", 0.0),
                "end": payload.get("end", 0.0),
                "score": result.score,
            })

        return retrieved_chunks
    except Exception:
        logger.exception("retrieval failed for video %s", video_id)
        return []
