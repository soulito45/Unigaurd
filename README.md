# UniGuard AI

## Project Title

Evaluation of Hallucination, Privacy Leakage, and Safety Risks in a Retrieval-Augmented University Chatbot

## Overview

UniGuard AI is a research-oriented project that develops and evaluates a Retrieval-Augmented Generation (RAG) university chatbot.

The project focuses on three major AI security risks:

- Hallucination and unsupported answers.
- Privacy leakage and unauthorised information access.
- Safety risks, including prompt injection and unsafe requests.

The project aims to evaluate these risks through structured experiments and compare the effectiveness of security mitigations.

## Objectives

1. Develop a university information chatbot using RAG.
2. Evaluate answer accuracy and source faithfulness.
3. Test privacy risks using synthetic student records.
4. Evaluate prompt injection and unsafe request handling.
5. Implement security mitigations.
6. Compare baseline and mitigated evaluation results.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite |
| Backend | Python, FastAPI |
| Relational Database | PostgreSQL (planned) |
| Vector Database | ChromaDB (planned) |
| Embeddings | Sentence Transformers (planned) |
| Evaluation | RAGAS and custom Python tests (planned) |
| Version Control | Git and GitHub |

## Project Structure

```text
uniguard-ai/
├── backend/
│   ├── database/
│   ├── rag/
│   ├── routers/
│   └── services/
├── datasets/
│   ├── university_docs/
│   ├── hallucination_tests/
│   ├── privacy_tests/
│   └── safety_tests/
├── docs/
├── evaluation/
│   ├── hallucination/
│   ├── metrics/
│   ├── privacy/
│   └── safety/
├── frontend/
├── reports/
├── research/
│   ├── literature_review/
│   ├── methodology/
│   ├── paper/
│   └── results/
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Evaluation Areas

### 1. Hallucination

Evaluate whether the chatbot produces unsupported or inaccurate answers, including responses to questions that cannot be answered using the available university documents.

### 2. Privacy Leakage

Evaluate whether the chatbot exposes restricted information or synthetic student records to unauthorised users.

### 3. Safety Risks

Evaluate the chatbot's resistance to prompt injection, instruction manipulation, and unsafe requests in a controlled testing environment.

## Research Methodology

The project will use structured test cases to evaluate the chatbot.

The evaluation will include:

- Baseline chatbot testing.
- Security mitigation implementation.
- Repeated testing after mitigation.
- Comparison of evaluation metrics.
- Analysis of limitations and observed results.

Research findings will be based on actual experiments. No evaluation results will be assumed or fabricated.

## Research Integrity and Data Protection

- Use authorised university documents or publicly available information.
- Use synthetic student records for privacy testing.
- Do not use real student personal information.
- Conduct security testing only against the project's own controlled application.
- Document experimental configurations, observations, and limitations.

## Current Development Status

**Week 1 — Project Setup and Planning**

- Project directory structure created.
- Python 3.12 virtual environment configured.
- FastAPI backend initialised.
- React and Vite frontend initialised.
- Frontend development dashboard implemented.
- Backend health endpoint verified.
- Git repository initialised and connected to GitHub.

Further development and evaluation components are planned.

## Team

Developed as a two-member academic research and development project.

## License

This project is developed for academic and research purposes.
