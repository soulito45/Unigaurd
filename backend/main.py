from fastapi import FastAPI

app = FastAPI(
    title="UniGuard AI",
    description="Evaluation of Hallucination, Privacy Leakage, and Safety Risks in a Retrieval-Augmented University Chatbot",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "project": "UniGuard AI",
        "status": "running",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
