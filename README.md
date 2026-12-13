# Ollama self-refine starter

A small research harness for self-improving code generation. A local model, served by
Ollama, writes Python functions for 10 problems. `harness.py` runs each problem's hidden
unit tests and gives the model up to 3 rounds to repair its own answer.

The starter runs end to end, but its results are poor, slow and not reproducible.

## Targets

| Metric | Target |
|---|---|
| Pass rate on the 10 problems | ≥ 90% |
| Rounds per problem | ≤ 3 |
| Time for one full run | ≤ 4 minutes |
| Reproducibility | two runs in a row give the same result for every problem (pass or fail, and the round) |

The model (`qwen2.5-coder:7b`), the problems and their tests stay unchanged.

## Files

- `self_refine.ipynb`: runs the benchmark and saves results
- `harness.py`: prompts, Ollama calls, code extraction, test runner, CSV report
- `problems.json`: the 10 problems and their hidden tests (made by `make_problems.py`)
- `final output 2.csv`: one row per `harness.report(...)` call

## Setup

```bash
python3 -m venv .venv && .venv/bin/pip install requests ipykernel notebook
bash scripts/start_notebook.sh
```

Ollama must be running with `qwen2.5-coder:7b` pulled.
