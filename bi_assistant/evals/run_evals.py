from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class EvaluationRecord:
    eval_id: str
    query: str
    route: str
    retrieval_score: float | None
    groundedness_score: float | None
    completeness_score: float | None
    latency_ms: float | None
    passed: bool | None
    notes: str


def load_eval_set(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        rows.append(json.loads(line))
    return rows


def evaluate_case(case: dict[str, Any]) -> EvaluationRecord:
    """
    How to implement this module:
    - Execute the assistant against each eval query.
    - Score retrieval relevance, groundedness, completeness, and latency.
    - Emit pass/fail based on threshold policy.

    Docs:
    - Evaluation concepts: https://python.langchain.com/docs/
    """

    raise NotImplementedError(
        "TODO[evals.evaluate_case]: Implement execution + scoring pipeline."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Run BI scaffold evaluations.")
    parser.add_argument(
        "--eval-set",
        type=Path,
        default=Path(__file__).parent / "bi_eval_set.jsonl",
        help="Path to eval cases JSONL.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).parent.parent / "outputs" / "logs" / "eval_results.jsonl",
        help="Where to write structured eval output.",
    )
    args = parser.parse_args()

    cases = load_eval_set(args.eval_set)
    print(f"Loaded {len(cases)} cases from {args.eval_set}")
    print("TODO: run evaluate_case(case) for each case and persist output records.")
    print("Scaffold note: evaluation logic is intentionally not implemented yet.")


if __name__ == "__main__":
    main()
