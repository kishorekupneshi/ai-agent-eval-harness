from __future__ import annotations

from typing import Any


def score_with_judge_rubric(
    result: dict[str, Any],
    expected_label: str,
    expected_citation: str,
) -> dict[str, Any]:
    # Evaluate classification accuracy against the approved golden label.
    label_match = result["label"] == expected_label
    # Check whether the citation is grounded in the returned payload or expected snippet.
    needle = expected_citation.lower()
    grounded = needle in result["citation"].lower() or needle in str(result).lower()
    passed = label_match and grounded

    return {
        "case_id": result["case_id"],
        "passed": passed,
        "groundedness": 1.0 if grounded else 0.0,
        "reason": "rubric pass" if passed else "label or citation mismatch",
    }