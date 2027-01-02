# UniGuard AI - Retrieval API

## 1. Overview
The retrieval API searches university document chunks stored in ChromaDB. It converts queries into embeddings using sentence-transformers/all-MiniLM-L6-v2 and retrieves relevant passages using cosine distance.

## 2. Endpoint
- Method: POST
- Path: /api/retrieval/search
- Content-Type: application/json

## 3. Request
{
  "query": "How do private clouds provide resources within an organization?",
  "top_k": 3
}

## 4. Response
The response contains the query, total result count, and retrieved passages with their text, source, page number, and distance.

## 5. Request Parameters
| Parameter | Type | Default | Description |
|---|---|---|---|
| query | string | Required | Search question, 1–2000 characters |
| top_k | integer | 3 | Number of results, between 1 and 10 |

## 6. Error Handling
- 422: Empty query, whitespace-only query, or invalid top_k.
- 500: Internal retrieval error.

## 7. Retrieval Process
1. Receive and validate the query.
2. Generate a query embedding.
3. Search the ChromaDB collection.
4. Return retrieved passages with source, page, and distance.

## 8. Testing
| Test | Expected result | Status |
|---|---|---|
| Empty query | 422 | Passed |
| Whitespace-only query | 422 | Passed |
| top_k = 15 | 422 | Passed |
| Valid private-cloud query | 200 | Passed |

## 9. Current Limitations
- Semantic similarity does not guarantee every passage answers the question.
- Distance is not a calibrated confidence score.
- Evaluation currently uses expected page numbers as a relevance proxy.
- The sample PDF is test material, not an official university knowledge base.
- Answer generation and security evaluation are planned for later development.

Interactive API documentation is available at /docs while the backend server is running.
