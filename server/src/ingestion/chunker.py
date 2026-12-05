"""
Chunking strategy:

Suppose transcript segments look like this:
[
    {"text": "Hello everyone", "offset": 0.7, "duration": 3.0},
    {"text": "Today we will learn RAG", "offset": 3.7, "duration": 5.0},
    {"text": "RAG stands for Retrieval Augmented Generation", "offset": 8.7, "duration": 7.0},
]

Consecutive segments are combined until approximately 30 seconds have passed.

Video timeline:
    |--- Chunk 1: 0-30s ---|--- Chunk 2: 30-60s ---|--- Chunk 3: 60-90s ---|

Final chunk object:
    {"chunk_id": 0, "text": "Hello everyone. Today we will learn RAG...", "start": 0.7, "end": 30.0}
"""

CHUNK_SECONDS = 30


def _build_chunk(chunk_id, segments):
    return {
        "chunk_id": chunk_id,
        "text": " ".join(segment["text"] for segment in segments),
        "start": float(segments[0]["offset"]),
        "end": float(segments[-1]["offset"]) + float(segments[-1]["duration"]),
    }


def chunk_transcript(segments):
    chunks = []
    current = []

    for segment in segments:
        offset = float(segment["offset"])
        duration = float(segment["duration"])
        if current and offset + duration - float(current[0]["offset"]) >= CHUNK_SECONDS:
            chunks.append(_build_chunk(len(chunks), current))
            current = []
        current.append(segment)

    if current:
        chunks.append(_build_chunk(len(chunks), current))

    return chunks
