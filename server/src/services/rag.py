# Coordinates retrieval, prompt construction and LLM generation
from src.core.config import settings
from src.core.logger import logger
from src.llm.groq_client import get_groq_client
from src.services.retrieval import retrieve


def _build_context(chunks):
    return "\n\n".join(
        f"[{float(chunk['start']):.2f}s - {float(chunk['end']):.2f}s] {chunk['text']}"
        for chunk in chunks
    )


def ask_llm(context: str, question: str):
    client = get_groq_client()

    sys_prompt = f"""
        Answer the question using only the information provided below.
        Do not hallucinate and only give answer from given context.
        Context:
        {context}
    """

    try:
        res = client.chat.completions.create(
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": question},
            ],
            model=settings.GROQ_MODEL,
        )
        return res.choices[0].message.content or ""
    except Exception:
        logger.exception("LLM request failed")
        return ""


def rag(question: str, video_id: str, user_id: str):
    try:
        chunks = retrieve(question, video_id, user_id)
        if not chunks:
            return {
                "answer": "No relevant transcript found for this video.",
                "sources": [],
            }

        answer = ask_llm(_build_context(chunks), question)
        return {"answer": answer, "sources": chunks}
    except Exception:
        logger.exception("rag failed for video %s", video_id)
        return {"answer": "", "sources": []}
