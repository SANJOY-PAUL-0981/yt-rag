from sentence_transformers import SentenceTransformer

from src.core import settings

_model = None


def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(settings.EMBEDDING_MODEL)
    return _model


def embedding_dimension():
    return get_model().get_embedding_dimension()


def embed_texts(texts):
    return get_model().encode(texts).tolist()
