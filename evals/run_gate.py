from __future__ import annotations

import json
import sys
from pathlib import Path

from evals.judge import score_with_judge_rubric
from src.agent import triage_failure_log


def main() -> int:
    # Load the golden evaluation set and score each output against the rubric.
    cases = json.loads(Path("datasets/golden_cases.json").read_text(encoding="utf-8"))
    scores = []

    for case in cases:
        output = triage_failure_log(case["id"], case["log"])
        scores.append(
            score_with_judge_rubric(
                output,
                case["expected_label"],
                case["expected_citation"],
            )
        )

    passed_count = sum(1 for item in scores if item["passed"])
    pass_rate = passed_count / len(scores) if scores else 0.0
    print(f"Eval Gate Pass Rate: {passed_count}/{len(scores)} ({pass_rate:.0%})")
    return 0 if pass_rate == 1.0 else 1


if __name__ == "__main__":
    sys.exit(main())