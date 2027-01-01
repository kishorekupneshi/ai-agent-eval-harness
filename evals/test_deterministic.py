import json
from pathlib import Path

from src.agent import VALID_LABELS, triage_failure_log


def test_golden_cases_schema_and_labels() -> None:
    # Load the golden dataset relative to the repository root.
    dataset_path = Path("datasets/golden_cases.json")
    cases = json.loads(dataset_path.read_text(encoding="utf-8"))

    # Verify every case satisfies taxonomy, label, and citation invariants.
    for case in cases:
        result = triage_failure_log(case["id"], case["log"])
        assert result["label"] in VALID_LABELS
        assert result["label"] == case["expected_label"]
        assert isinstance(result["citation"], str) and len(result["citation"]) > 0
        assert result["latency_ms"] >= 0
        assert result["estimated_tokens"] >= 1