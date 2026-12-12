import uuid

from qdrant_client import QdrantClient, models

from src.core import settings

COLLECTION_NAME = "youtube_transcripts"


def get_client():
    return QdrantClient(url=settings.QDRANT_URL, api_key=settings.QDRANT_API_KEY, timeout=60)


def ensure_payload_indexes(client, collection_name=COLLECTION_NAME):
    """Payload indexes must exist before any filtered count/search is attempted."""
    if not client.collection_exists(collection_name):
        return

    schema = client.get_collection(collection_name).payload_schema
    for field in ("video_id", "user_id"):
        if field not in schema:
            client.create_payload_index(
                collection_name=collection_name,
                field_name=field,
                field_schema=models.PayloadSchemaType.KEYWORD,
                wait=True,
            )


def ensure_collection(client, vector_size, collection_name=COLLECTION_NAME):
    if not client.collection_exists(collection_name):
        client.create_collection(
            collection_name=collection_name,
            vectors_config=models.VectorParams(
                size=vector_size,
                distance=models.Distance.COSINE,
            ),
        )

    ensure_payload_indexes(client, collection_name)


def _chat_filter(video_id, user_id=None):
    conditions: list[models.Condition] = [
        models.FieldCondition(
            key="video_id",
            match=models.MatchValue(value=video_id),
        )
    ]
    if user_id is not None:
        conditions.append(
            models.FieldCondition(
                key="user_id",
                match=models.MatchValue(value=str(user_id)),
            )
        )
    return models.Filter(must=conditions)


def video_exists(client, video_id, user_id=None, collection_name=COLLECTION_NAME):
    if not client.collection_exists(collection_name):
        return False
    ensure_payload_indexes(client, collection_name)
    return client.count(
        collection_name=collection_name,
        count_filter=_chat_filter(video_id, user_id),
    ).count > 0


def upsert_chunks(
    client, video_id, chunks, vectors, user_id, collection_name=COLLECTION_NAME
):
    owner = str(user_id)
    points = [
        models.PointStruct(
            id=str(uuid.uuid5(uuid.NAMESPACE_URL, f"{owner}:{video_id}:{chunk['chunk_id']}")),
            vector=vector,
            payload={
                "user_id": owner,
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


def search(
    client, vector, top_k, video_id, user_id, collection_name=COLLECTION_NAME
):
    return client.query_points(
        collection_name=collection_name,
        query=vector,
        query_filter=_chat_filter(video_id, user_id),
        limit=top_k,
        with_payload=True,
    ).points


def delete_video(client, video_id, user_id=None, collection_name=COLLECTION_NAME):
    client.delete(
        collection_name=collection_name,
        points_selector=models.FilterSelector(
            filter=_chat_filter(video_id, user_id)
        ),
    )


def delete_user_chunks(client, user_id, collection_name=COLLECTION_NAME):
    """Remove every chunk belonging to a user (one chat per user)."""
    if not client.collection_exists(collection_name):
        return
    client.delete(
        collection_name=collection_name,
        points_selector=models.FilterSelector(
            filter=models.Filter(
                must=[
                    models.FieldCondition(
                        key="user_id",
                        match=models.MatchValue(value=str(user_id)),
                    )
                ]
            )
        ),
    )
