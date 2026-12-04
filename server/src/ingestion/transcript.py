#Extract YouTube video transcripts
import httpx
from src.core.config import settings


def get_transcript(url: str):
    headers = {
        'x-rapidapi-key': settings.YT_RAPID_API_KEY,
        'x-rapidapi-host': settings.YT_RAPID_API_HOST
    }

    response = httpx.get(
        f"https://{settings.YT_RAPID_API_HOST}/api/transcript-with-url",
        headers=headers,
        params={"url": url, "flat_text": "false", "lang": "en"},
        timeout=30.0,
    )

    return response.json()