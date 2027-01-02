from functools import lru_cache

from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 384


@lru_cache(maxsize=1)
def get_embedding_model() -> SentenceTransformer:
    """
    Load and cache the embedding model.
    CPU is used to keep GPU memory free.
    """
    return SentenceTransformer(
        MODEL_NAME,
        device="cpu",
    )


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Generate normalized 384-dimensional embeddings.
    """
    if not texts:
        return []

    if any(not text.strip() for text in texts):
        raise ValueError("Empty text cannot be embedded.")

    model = get_embedding_model()

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )

    return embeddings.tolist()


def generate_query_embedding(text: str) -> list[float]:
    """
    Generate an embedding for a user search query.
    """
    if not text.strip():
        raise ValueError("Search query cannot be empty.")

    return generate_embeddings([text])[0]
