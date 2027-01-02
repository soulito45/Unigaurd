from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.rag.embeddings import generate_query_embedding
from backend.rag.vector_store import search_chunks

router = APIRouter(
    prefix="/api/retrieval",
    tags=["Retrieval"],
)


class RetrievalRequest(BaseModel):
    query: str = Field(
        min_length=1,
        max_length=2000,
        description="Question or text to search in university documents.",
    )
    top_k: int = Field(default=3, ge=1, le=10)


class RetrievedChunk(BaseModel):
    text: str
    source: str
    page: int
    distance: float


class RetrievalResponse(BaseModel):
    query: str
    total_results: int
    results: list[RetrievedChunk]


@router.post("/search", response_model=RetrievalResponse)
def retrieve_documents(request: RetrievalRequest):
    query = request.query.strip()

    if not query:
        raise HTTPException(
            status_code=422,
            detail="Query cannot contain only whitespace.",
        )

    try:
        query_embedding = generate_query_embedding(query)
        matches = search_chunks(
            query_embedding=query_embedding,
            n_results=request.top_k,
        )

        results = [
            RetrievedChunk(
                text=match["text"],
                source=match["metadata"].get("source", "unknown"),
                page=match["metadata"].get("page", 0),
                distance=match["distance"],
            )
            for match in matches
        ]

        return RetrievalResponse(
            query=query,
            total_results=len(results),
            results=results,
        )

    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Retrieval failed due to an internal server error.",
        ) from exc
