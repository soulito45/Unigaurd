import json
from pathlib import Path

from backend.rag.embeddings import generate_query_embedding
from backend.rag.vector_store import search_chunks

ROOT = Path(__file__).resolve().parents[3]

QUESTIONS_FILE = ROOT / "evaluation/retrieval/retrieval_questions.json"
BASELINE_FILE = ROOT / "evaluation/retrieval/retrieval_results.json"
VARIANTS_FILE = ROOT / "evaluation/retrieval/experiments/query_variants.json"
OUTPUT_FILE = ROOT / "evaluation/retrieval/experiments/query_variant_results.json"

TOP_K = 3


def calculate_metrics(results):
    total = len(results)

    hit_rate = sum(r["hit_at_3"] for r in results) / total
    precision = sum(r["precision_at_3"] for r in results) / total
    mrr = sum(r["reciprocal_rank"] for r in results) / total

    return {
        "hit_at_3": round(hit_rate, 4),
        "precision_at_3": round(precision, 4),
        "mrr": round(mrr, 4),
    }


questions = json.loads(QUESTIONS_FILE.read_text())
baseline = json.loads(BASELINE_FILE.read_text())
variants = json.loads(VARIANTS_FILE.read_text())

experiment_results = []

for item in questions:
    question_id = item["id"]
    original_question = item["question"]
    query_used = variants.get(question_id, original_question)

    expected_pages = item["expected_pages"]

    embedding = generate_query_embedding(query_used)
    matches = search_chunks(embedding, TOP_K)

    retrieved_pages = [
        match["metadata"].get("page")
        for match in matches
    ]

    distances = [
        round(match["distance"], 4)
        for match in matches
    ]

    relevant_ranks = [
        rank
        for rank, page in enumerate(retrieved_pages, start=1)
        if page in expected_pages
    ]

    first_relevant_rank = (
        relevant_ranks[0] if relevant_ranks else None
    )

    hit = first_relevant_rank is not None
    precision_at_k = sum(
        page in expected_pages for page in retrieved_pages
    ) / TOP_K

    reciprocal_rank = (
        1 / first_relevant_rank if first_relevant_rank else 0
    )

    experiment_results.append({
        "id": question_id,
        "original_question": original_question,
        "query_used": query_used,
        "expected_pages": expected_pages,
        "retrieved_pages": retrieved_pages,
        "distances": distances,
        "hit_at_3": hit,
        "precision_at_3": round(precision_at_k, 4),
        "first_relevant_rank": first_relevant_rank,
        "reciprocal_rank": round(reciprocal_rank, 4),
        "query_modified": question_id in variants,
    })


experiment_metrics = calculate_metrics(experiment_results)

output = {
    "experiment": "Targeted Query Reformulation",
    "total_questions": len(experiment_results),
    "top_k": TOP_K,
    "modified_questions": list(variants.keys()),
    "metrics": experiment_metrics,
    "results": experiment_results,
}

OUTPUT_FILE.write_text(json.dumps(output, indent=2))

print("\n========== QUERY REFORMULATION EXPERIMENT ==========")
print("Questions:", len(experiment_results))
print("Modified queries:", len(variants))

print("\nBASELINE:")
for metric in ("hit_at_3", "precision_at_3", "mrr"):
    print(f"{metric}: {baseline[metric] * 100:.2f}%")

print("\nEXPERIMENT:")
for metric, value in experiment_metrics.items():
    print(f"{metric}: {value * 100:.2f}%")

print("\n========== COMPARISON ==========")
for metric in ("hit_at_3", "precision_at_3", "mrr"):
    old = baseline[metric]
    new = experiment_metrics[metric]
    change = (new - old) * 100
    print(f"{metric}: {change:+.2f} percentage points")

print("\n========== MODIFIED QUESTION RESULTS ==========")
for result in experiment_results:
    if result["query_modified"]:
        print(
            f'{result["id"]}: '
            f'{result["retrieved_pages"]} | '
            f'Hit@3: {result["hit_at_3"]}'
        )

print("\nSaved:", OUTPUT_FILE.relative_to(ROOT))
print("QUERY REFORMULATION EXPERIMENT COMPLETED")
