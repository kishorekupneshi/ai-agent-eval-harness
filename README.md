# AI Agent Eval Harness

Deterministic schema checks, rubric-based evaluation scoring, and a CI release gate for a failure-log triage agent.

## Architecture
Raw CI/CD Logs -> src/agent.py (taxonomy + latency/token telemetry)
               -> evals/test_deterministic.py (pytest invariants)
               -> evals/judge.py + evals/run_gate.py (gate runner)
               -> .github/workflows/eval-gate.yml (PR & main CI gate)

## Quickstart
```bash
python -m pip install -r requirements.txt
python -m pytest -q
python -m evals.run_gate```
