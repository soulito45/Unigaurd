import hashlib
import os
from pathlib import Path
from typing import Any

import chromadb

PROJECT_ROOT = Path(__file__).resolve().parents[2]

CHROMA_PATH = Path(
    os.getenv(
        "CHROMA_PERSIST_DIRECTORY",
        str(PROJECT_ROOT / "data" / "chroma"),
    )
)

if not CHROMA_PATH.is_absolute():
    CHROMA_PATH = PROJECT_ROOT / CHROMA_PATH

COLLECTION_NAME = "uniguard_university_docs"


def get_chroma_client() -> chromadb.PersistentClient:
    CHROMA_PATH.mkdir(parents=True, exist_ok=True)
    return chromadb.PersistentClient(path=str(CHROMA_PATH))


def get_collection():
    client = get_chroma_client()
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )


def create_chunk_id(metadata: dict[str, Any]) -> str:
    identity = (
        f"{metadata.get('source', 'unknown')}:"
        f"{metadata.get('page', 0)}:"
        f"{metadata.get('chunk_index', 0)}"
    )
    return hashlib.sha256(identity.encode("utf-8")).hexdigest()


def store_chunks(
    chunks: list[dict[str, Any]],
    embeddings: list[list[float]],
) -> int:
    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match.")

    if not chunks:
        return 0

    ids = []
    documents = []
    metadatas = []

    for chunk in chunks:
        content = chunk.get("text", "").strip()
        metadata = chunk.get("metadata", {})

        if not content:
            raise ValueError("Chunk text cannot be empty.")

        ids.append(create_chunk_id(metadata))
        documents.append(content)

        safe_metadata = {
            key: value
            for key, value in metadata.items()
            if isinstance(value, (str, int, float, bool))
        }
        metadatas.append(safe_metadata)

    collection = get_collection()

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    return len(ids)


def search_chunks(
    query_embedding: list[float],
    n_results: int = 5,
) -> list[dict[str, Any]]:
    if not query_embedding:
        raise ValueError("Query embedding cannot be empty.")

    if n_results <= 0:
        raise ValueError("n_results must be greater than zero.")

    collection = get_collection()
    total = collection.count()

    if total == 0:
        return []

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(n_results, total),
        include=["documents", "metadatas", "distances"],
    )

    matches = []

    for index, document in enumerate(results["documents"][0]):
        matches.append({
            "text": document,
            "metadata": results["metadatas"][0][index],
            "distance": results["distances"][0][index],
        })

    return matches
