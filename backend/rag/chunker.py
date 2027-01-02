import re
from typing import Any


def split_long_paragraph(
    paragraph: str,
    chunk_size: int,
    chunk_overlap: int,
) -> list[str]:

    words = paragraph.split()
    chunks = []
    current = []

    for word in words:
        candidate = " ".join(current + [word])

        if len(candidate) <= chunk_size:
            current.append(word)
            continue

        if current:
            chunks.append(" ".join(current))

        overlap_words = []
        overlap_length = 0

        for previous_word in reversed(current):
            if overlap_length + len(previous_word) + 1 > chunk_overlap:
                break

            overlap_words.insert(0, previous_word)
            overlap_length += len(previous_word) + 1

        current = overlap_words + [word]

    if current:
        chunks.append(" ".join(current))

    return chunks


def chunk_text(
    text: str,
    chunk_size: int = 1200,
    chunk_overlap: int = 150,
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("Invalid chunk overlap.")

    paragraphs = [
        re.sub(r"\s+", " ", paragraph).strip()
        for paragraph in re.split(r"\n\s*\n+", text.strip())
        if paragraph.strip()
    ]

    chunks = []
    current = ""

    for paragraph in paragraphs:

        if len(paragraph) > chunk_size:
            if current:
                chunks.append(current)
                current = ""

            chunks.extend(
                split_long_paragraph(
                    paragraph,
                    chunk_size,
                    chunk_overlap,
                )
            )
            continue

        candidate = f"{current}\n\n{paragraph}".strip()

        if len(candidate) <= chunk_size:
            current = candidate
        else:
            if current:
                chunks.append(current)

            # Start a fresh chunk; don't repeat complete paragraphs.
            current = paragraph

    if current:
        chunks.append(current)

    return chunks


def chunk_documents(
    documents: list[dict[str, Any]],
    chunk_size: int = 1200,
    chunk_overlap: int = 150,
) -> list[dict[str, Any]]:

    all_chunks = []

    for document in documents:
        chunks = chunk_text(
            document.get("text", ""),
            chunk_size,
            chunk_overlap,
        )

        for index, chunk in enumerate(chunks, start=1):
            all_chunks.append({
                "text": chunk,
                "metadata": {
                    **document.get("metadata", {}),
                    "chunk_index": index,
                },
            })

    return all_chunks
