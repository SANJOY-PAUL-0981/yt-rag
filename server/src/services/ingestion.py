# Coordinates transcript extraction, chunking, embedding and storage
import re

from src.ingestion.chunker import chunk_transcript
from src.ingestion.embeddings import embed_texts, embedding_dimension
from src.ingestion.transcript import get_transcript
from src.vectorstore import qdrant

COLLECTION_NAME = qdrant.COLLECTION_NAME


def _video_id(url):
    match = re.search(r"(?:v=|youtu\.be/|/shorts/|/embed/)([\w-]{11})", url)
    return match.group(1) if match else url


def ingest_video(url):
    response = get_transcript(url)
    chunks = chunk_transcript(response["transcript"])
    vectors = embed_texts([chunk["text"] for chunk in chunks])

    client = qdrant.get_client()
    qdrant.ensure_collection(client, embedding_dimension(), COLLECTION_NAME)
    qdrant.upsert_chunks(client, _video_id(url), chunks, vectors, COLLECTION_NAME)

    return len(chunks)
