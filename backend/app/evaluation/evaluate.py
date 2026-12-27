import json
from pathlib import Path

from app.services.retriever import retrieve


def reciprocal_rank(results: list[dict], expected_source: str) -> float:
    for rank, item in enumerate(results, start=1):
        if item["metadata"].get("source") == expected_source:
            return 1.0 / rank
    return 0.0


def run_evaluation(top_k: int = 4) -> dict:
    dataset_path = Path(__file__).with_name("test_questions.json")
    questions = json.loads(dataset_path.read_text(encoding="utf-8"))

    reciprocal_ranks = []
    precision_values = []
    recall_values = []

    for test in questions:
        expected_source = test["expected_source"]
        if expected_source is None:
            continue
        results = retrieve(test["question"], top_k=top_k)
        relevant = [
            item
            for item in results
            if item["metadata"].get("source") == expected_source
        ]
        reciprocal_ranks.append(reciprocal_rank(results, expected_source))
        precision_values.append(
            len(relevant) / len(results) if results else 0.0
        )
        recall_values.append(1.0 if relevant else 0.0)

    return {
        "questions": len(questions),
        "retrieval_questions": len(reciprocal_ranks),
        "top_k": top_k,
        "precision_at_k": (
            sum(precision_values) / len(precision_values)
            if precision_values else 0.0
        ),
        "recall_at_k": (
            sum(recall_values) / len(recall_values)
            if recall_values else 0.0
        ),
        "mrr": (
            sum(reciprocal_ranks) / len(reciprocal_ranks)
            if reciprocal_ranks else 0.0
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_evaluation(), indent=2))
