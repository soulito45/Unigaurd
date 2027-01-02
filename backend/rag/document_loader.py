from pathlib import Path

from pypdf import PdfReader


def load_pdf(file_path: str | Path) -> list[dict]:
    """
    Extract text from a PDF and preserve page-level metadata.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF file not found: {path}")

    if not path.is_file():
        raise ValueError("Provided path is not a file.")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    try:
        reader = PdfReader(str(path), strict=False)

        if reader.is_encrypted:
            raise ValueError("Encrypted PDFs are not supported.")

        documents = []

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                documents.append({
                    "text": text,
                    "metadata": {
                        "source": path.name,
                        "page": page_number,
                    },
                })

        if not documents:
            raise ValueError(
                "No extractable text found. The PDF may be scanned or empty."
            )

        return documents

    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Could not read PDF: {exc}") from exc
