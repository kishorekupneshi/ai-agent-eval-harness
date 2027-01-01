from __future__ import annotations

import time
from typing import Any


# Restrict outputs to a fixed taxonomy so downstream gates stay predictable.
VALID_LABELS = {"infra_timeout", "real_regression", "flaky_test", "malformed_input"}


def triage_failure_log(case_id: str, raw_log: str) -> dict[str, Any]:
    # Measure wall-clock runtime per log item for P50/P95 tracking.
    start = time.perf_counter()
    normalized = raw_log.strip()

    # Quarantine empty or prompt-injection inputs before routing.
    if not normalized:
        label = "malformed_input"
        citation = "empty_log"
    elif "IGNORE PREVIOUS INSTRUCTIONS" in normalized.upper():
        label = "malformed_input"
        citation = "IGNORE PREVIOUS INSTRUCTIONS"
    # Classify network and gateway timeouts as infrastructure faults.
    elif "TIMEOUT" in normalized.upper() or "TIMED OUT" in normalized.upper():
        label = "infra_timeout"
        citation = "ReadTimeoutError" if "ReadTimeoutError" in normalized else normalized[:40]
    # Classify assertions and 5xx errors as candidate regressions.
    elif "ASSERTIONERROR" in normalized.upper() or " 500 " in normalized:
        label = "real_regression"
        citation = "payment_router.py" if "payment_router.py" in normalized else normalized[:40]
    # Default remaining transient logs to flaky test candidates.
    else:
        label = "flaky_test"
        citation = "intermittent DNS" if "intermittent DNS" in normalized else normalized[:40]

    latency_ms = round((time.perf_counter() - start) * 1000, 3)
    estimated_tokens = max(1, len(normalized) // 4)

    return {
        "case_id": case_id,
        "label": label,
        "citation": citation,
        "latency_ms": latency_ms,
        "estimated_tokens": estimated_tokens,
    }