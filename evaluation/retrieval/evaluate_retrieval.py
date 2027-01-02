import json
from pathlib import Path

from backend.rag.embeddings import generate_query_embedding
from backend.rag.vector_store import search_chunks, get_collection


BASE_DIR = Path(__file__).resolve().parents[2]
QUESTIONS_FILE = BASE_DIR / "evaluation/retrieval/retrieval_questions.json"
RESULTS_FILE = BASE_DIR / "evaluation/retrieval/retrieval_results.json"

TOP_K = 3


def main():
    questions = json.loads(QUESTIONS_FILE.read_text(encoding="utf-8"))

    if get_collection().count() == 0:
        raise RuntimeError("ChromaDB collection is empty.")

    results_data = []
    hits = 0
    precision_scores = []
    reciprocal_ranks = []

    print("========== RETRIEVAL EVALUATION ==========")
    print("Questions:", len(questions))
    print("Top K:", TOP_K)
    print("Database records:", get_collection().count())

    for question_data in questions:
        question_id = question_data["id"]
        query = question_data["question"]
        expected_pages = set(question_data["expected_pages"])

        embedding = generate_query_embedding(query)
        retrieved = search_chunks(embedding, n_results=TOP_K)

        retrieved_pages = [
            item["metadata"].get("page")
            for item in retrieved
        ]

        relevant = [
            page in expected_pages
            for page in retrieved_pages
        ]

        hit = any(relevant)
        precision = sum(relevant) / TOP_K

        first_relevant_rank = next(
            (
                rank
                for rank, is_relevant in enumerate(relevant, start=1)
                if is_relevant
            ),
            None,
        )

        reciprocal_rank = (
            1 / first_relevant_rank
            if first_relevant_rank is not None
            else 0
        )

        hits += int(hit)
        precision_scores.append(precision)
        reciprocal_ranks.append(reciprocal_rank)

        results_data.append({
            "id": question_id,
            "question": query,
            "expected_pages": sorted(expected_pages),
            "retrieved_pages": retrieved_pages,
            "distances": [
                round(item["distance"], 4)
                for item in retrieved
            ],
            "hit_at_3": hit,
            "precision_at_3": round(precision, 4),
            "first_relevant_rank": first_relevant_rank,
            "reciprocal_rank": round(reciprocal_rank, 4),
        })

        status = "HIT" if hit else "MISS"
        print(
            f"{question_id} | {status} | "
            f"Expected: {sorted(expected_pages)} | "
            f"Retrieved: {retrieved_pages}"
        )

    total = len(questions)
    hit_rate = hits / total
    mean_precision = sum(precision_scores) / total
    mean_reciprocal_rank = sum(reciprocal_ranks) / total

    summary = {
        "total_questions": total,
        "top_k": TOP_K,
        "hit_at_3": round(hit_rate, 4),
        "precision_at_3": round(mean_precision, 4),
        "mrr": round(mean_reciprocal_rank, 4),
        "results": results_data,
    }

    RESULTS_FILE.write_text(
        json.dumps(summary, indent=2),
        encoding="utf-8",
    )

    print("\n========== FINAL METRICS ==========")
    print(f"Hit@3:       {hit_rate:.2%}")
    print(f"Precision@3: {mean_precision:.2%}")
    print(f"MRR:         {mean_reciprocal_rank:.4f}")
    print("Results saved:", RESULTS_FILE)


if __name__ == "__main__":
    main()
