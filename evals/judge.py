from __future__ import annotations

import os
from typing import Any


def _llm_judge_placeholder(
    result: dict[str, Any],
    expected_label: str,
    expected_citation: str,
) -> dict[str, Any]:
    # Placeholder hook for wiring an external LLM judge via API key in production.
    return {
        "case_id": result["case_id"],
        "passed": False,
        "groundedness": 0.0,
        "mode": "llm_judge",
        "reason": "USE_LLM_JUDGE=1 set, but no provider client is configured; configure API key to enable.",
    }


def score_with_judge_rubric(
    result: dict[str, Any],
    expected_label: str,
    expected_citation: str,
) -> dict[str, Any]:
    # Keep CI free and deterministic unless explicitly opted into LLM judging.
    if os.getenv("USE_LLM_JUDGE") == "1":
        return _llm_judge_placeholder(result, expected_label, expected_citation)

    # Evaluate classification accuracy against the approved golden label.
    label_match = result["label"] == expected_label
    # Check whether the citation is grounded in the returned payload.
    needle = expected_citation.lower()
    grounded = needle in result["citation"].lower() or needle in str(result).lower()
    passed = label_match and grounded

    return {
        "case_id": result["case_id"],
        "passed": passed,
        "groundedness": 1.0 if grounded else 0.0,
        "mode": "deterministic_rubric",
        "reason": "rubric pass" if passed else "label or citation mismatch",
    }