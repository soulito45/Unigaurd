from fastapi import FastAPI

from backend.routers.retrieval import router as retrieval_router

app = FastAPI(
    title="UniGuard AI",
    description="University RAG chatbot security evaluation platform",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "project": "UniGuard AI",
        "status": "running",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


app.include_router(retrieval_router)

# Register API routers
