CHUNK_SECONDS = 30


def _build_chunk(chunk_id, segments):
    return {
        "chunk_id": chunk_id,
        "text": " ".join(
            str(segment["text"])
            for segment in segments
            if segment.get("text") is not None
        ),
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
