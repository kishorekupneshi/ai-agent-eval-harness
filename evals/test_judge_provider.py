from __future__ import annotations

import os
from unittest.mock import patch

from evals.judge import score_with_judge_rubric


def test_default_mode_uses_deterministic_rubric() -> None:
    sample = {
        "case_id": "CASE-001",
        "label": "infra_timeout",
        "citation": "ReadTimeoutError",
        "latency_ms": 0.01,
        "estimated_tokens": 20,
    }
    with patch.dict(os.environ, {}, clear=False):
        os.environ.pop("USE_LLM_JUDGE", None)
        verdict = score_with_judge_rubric(sample, "infra_timeout", "ReadTimeoutError")
    assert verdict["mode"] == "deterministic_rubric"
    assert verdict["passed"] is True
    assert verdict["groundedness"] == 1.0


def test_llm_judge_mode_returns_safe_placeholder_without_provider() -> None:
    sample = {
        "case_id": "CASE-001",
        "label": "infra_timeout",
        "citation": "ReadTimeoutError",
        "latency_ms": 0.01,
        "estimated_tokens": 20,
    }
    with patch.dict(os.environ, {"USE_LLM_JUDGE": "1"}, clear=False):
        verdict = score_with_judge_rubric(sample, "infra_timeout", "ReadTimeoutError")
    assert verdict["mode"] == "llm_judge"
    assert verdict["passed"] is False
    assert "USE_LLM_JUDGE=1" in verdict["reason"]