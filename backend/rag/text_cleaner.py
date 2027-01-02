import re


def clean_text(text: str) -> str:
    """
    Clean extracted PDF text while preserving paragraph structure.
    """
    if not text or not text.strip():
        return ""

    text = text.replace("\x00", "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove trailing spaces from each line.
    lines = [line.strip() for line in text.split("\n")]

    # Remove excessive blank lines.
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Normalize repeated spaces and tabs.
    text = re.sub(r"[ \t]{2,}", " ", text)

    return text.strip()


def clean_documents(documents: list[dict]) -> list[dict]:
    """
    Clean document text without changing its metadata.
    """
    cleaned_documents = []

    for document in documents:
        cleaned_text = clean_text(document.get("text", ""))

        if cleaned_text:
            cleaned_documents.append({
                "text": cleaned_text,
                "metadata": document["metadata"].copy(),
            })

    return cleaned_documents
