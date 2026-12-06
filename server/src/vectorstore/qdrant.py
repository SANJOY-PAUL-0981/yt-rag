import uuid

from qdrant_client import QdrantClient, models

from src.core import settings

COLLECTION_NAME = "youtube_transcripts"


def get_client():
    return QdrantClient(url=settings.QDRANT_URL, api_key=settings.QDRANT_API_KEY)


def ensure_collection(client, vector_size, collection_name=COLLECTION_NAME):
    if not client.collection_exists(collection_name):
        client.create_collection(
            collection_name=collection_name,
            vectors_config=models.VectorParams(
                size=vector_size,
                distance=models.Distance.COSINE,
            ),
        )

    if "video_id" not in client.get_collection(collection_name).payload_schema:
        client.create_payload_index(
            collection_name=collection_name,
            field_name="video_id",
            field_schema=models.PayloadSchemaType.KEYWORD,
            wait=True,
        )


def _video_filter(video_id):
    return models.Filter(
        must=[
            models.FieldCondition(
                key="video_id",
                match=models.MatchValue(value=video_id),
            )
        ]
    )


def video_exists(client, video_id, collection_name=COLLECTION_NAME):
    if not client.collection_exists(collection_name):
        return False
    return client.count(
        collection_name=collection_name,
        count_filter=_video_filter(video_id),
    ).count > 0


def upsert_chunks(client, video_id, chunks, vectors, collection_name=COLLECTION_NAME):
    points = [
        models.PointStruct(
            id=str(uuid.uuid5(uuid.NAMESPACE_URL, f"{video_id}:{chunk['chunk_id']}")),
            vector=vector,
            payload={
                "video_id": video_id,
                "chunk_id": chunk["chunk_id"],
                "text": chunk["text"],
                "start": chunk["start"],
                "end": chunk["end"],
            },
        )
        for chunk, vector in zip(chunks, vectors)
    ]
    client.upsert(collection_name=collection_name, points=points)
    return len(points)


def search(client, vector, top_k, video_id=None, collection_name=COLLECTION_NAME):
    return client.query_points(
        collection_name=collection_name,
        query=vector,
        query_filter=_video_filter(video_id) if video_id else None,
        limit=top_k,
        with_payload=True,
    ).points


def delete_video(client, video_id, collection_name=COLLECTION_NAME):
    client.delete(
        collection_name=collection_name,
        points_selector=models.FilterSelector(filter=_video_filter(video_id)),
    )
