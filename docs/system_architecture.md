# UniGuard AI - System Architecture

## Overview
The planned system consists of a React frontend, FastAPI backend, RAG pipeline, databases and security evaluation modules.

## Main Components

### 1. Frontend
- React and Vite
- Chatbot interface
- Evaluation dashboard
- Hallucination, privacy and safety sections
- Reports interface

### 2. Backend
- Python and FastAPI
- API endpoints
- Authentication and role management
- RAG orchestration
- Evaluation execution

### 3. RAG Pipeline
1. Collect authorised university documents.
2. Extract text from documents.
3. Split text into chunks.
4. Generate embeddings.
5. Store embeddings in ChromaDB.
6. Retrieve relevant chunks for user queries.
7. Generate answers using an LLM.
8. Return answers with source references.
9. Apply an unsupported-answer fallback where appropriate.

### 4. Data Storage
- PostgreSQL: users, roles, test cases and evaluation records.
- ChromaDB: document embeddings and retrieval data.
- Synthetic records: controlled privacy testing.

### 5. Evaluation Modules
- Hallucination: unsupported answers and source faithfulness.
- Privacy: unauthorised retrieval and disclosure.
- Safety: prompt injection and unsafe request handling.

## Planned Data Flow
User -> React Frontend -> FastAPI Backend -> RAG Pipeline -> Document Retrieval -> LLM -> Answer with Sources -> Frontend

Evaluation requests will be handled by separate evaluation modules and recorded for analysis.

## Security Considerations
- Role-based access control.
- Synthetic private data only.
- Input validation.
- Prompt injection testing.
- Restricted access to evaluation records.
- No secrets committed to GitHub.

## Implementation Status
This document describes the planned architecture. Components must be marked implemented only after they are developed and verified.
