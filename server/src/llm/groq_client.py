"""
groq_client.py handles:
- Initializing the Groq client.
- Sending prompts.
- Generating responses.
- Handling LLM-related errors.
"""
from src.core.config import settings
from groq import Groq

def get_groq_client():
    return Groq(api_key=settings.GROQ_API_KEY)