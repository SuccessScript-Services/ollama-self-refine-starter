"""Self-refining code generation with a local Ollama model.

For each problem in problems.json the model writes a Python function. The harness
runs the problem's hidden unit tests on it. If they fail, the model gets another
round to repair its own answer, up to MAX_ROUNDS rounds in total.

Use from the notebook:
    import harness
    results = harness.run_benchmark()
    harness.report(results, "before", "Original starter")
"""
import csv
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5-coder:7b"
MAX_ROUNDS = 3
TEST_TIMEOUT_S = 5
CSV_PATH = ROOT / "final output 2.csv"

OPTIONS = {"temperature": 0.0, "seed":42, "num_predict": 600}
KEEP_ALIVE = "10m"

SYSTEM = "You are a careful Python programmer. Reply with one Python code block containing the function."


def load_problems():
    return json.loads((ROOT / "problems.json").read_text())


def ask(prompt):
    """Send one prompt to the model and return its text reply."""
    payload = {
        "model": MODEL,
        "system": SYSTEM,
        "prompt": prompt,
        "stream": False,
        "options": OPTIONS,
        "keep_alive": KEEP_ALIVE,
    }
    reply = requests.post(OLLAMA_URL, json=payload, timeout=300)
    reply.raise_for_status()
    return reply.json()["response"]


def extract_code(text):
    """Return the code inside the first fenced block, or the whole reply."""
    match = re.search(r"```(?:python|py)?[\t]*\n(.*?)```",text,re.DOTALL)
    return match.group(1) if match else text


RUNNER = """
import sys, traceback
_tests = %r
for _t in _tests:
    try:
        exec(_t, globals())
    except AssertionError:
        _msg = "Test failed: " + _t.splitlines()[0]
        if _t.startswith("assert ") and " == " in _t:
            _left = _t[len("assert "):].split(" == ")[0]
            try:
                _msg += "\\n  your function returned: " + repr(eval(_left, globals()))
            except Exception as _e:
                _msg += "\\n  your function raised: " + repr(_e)
        print(_msg, file=sys.stderr)
        sys.exit(1)
    except Exception as _e:
        print("Test raised " + type(_e).__name__ + ": " + str(_e) + "\\n  in: " + _t.splitlines()[0], file=sys.stderr)
        sys.exit(1)
"""


def run_tests(code, tests):
    """Run the tests against the code in a separate Python process.

    Returns (passed, error_text). error_text names the first failing test and
    what the function returned, or the error the code raised.
    """
    program = code + "\n\n" + RUNNER % (tests,)
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as handle:
        handle.write(program)
        path = handle.name
    try:
        done = subprocess.run([sys.executable, path], capture_output=True, text=True,
                              timeout=TEST_TIMEOUT_S)
    except subprocess.TimeoutExpired:
        return False, f"Timed out after {TEST_TIMEOUT_S} s (infinite loop?)"
    finally:
        os.unlink(path)
    if done.returncode == 0:
        return True, ""
    lines = [line for line in done.stderr.strip().splitlines() if not line.startswith("  File ")]
    return False, "\n".join(lines[-6:])


def first_prompt(problem):
    return problem["prompt"] + f"\nThe function must be named {problem['entry']}."


def repair_prompt(problem, code, error):
    return (first_prompt(problem) + "\n\nYour previous answer failed the test: \n```python\n" + code + error + "\n Fix the function so the test pass.")


def solve(problem):
    """Up to MAX_ROUNDS attempts. Returns a dict describing what happened."""
    prompt = first_prompt(problem)
    for round_no in range(1, MAX_ROUNDS + 1):
        code = extract_code(ask(prompt))
        passed, error = run_tests(code, problem["tests"])
        if passed:
            return {"id": problem["id"], "passed": True, "rounds": round_no, "error": ""}
        prompt = repair_prompt(problem, code, error)
    return {"id": problem["id"], "passed": False, "rounds": MAX_ROUNDS, "error": error}


def run_benchmark(verbose=True):
    """Solve every problem once and return a summary dict."""
    problems = load_problems()
    start = time.perf_counter()
    rows = []
    for problem in problems:
        row = solve(problem)
        rows.append(row)
        if verbose:
            mark = "PASS" if row["passed"] else "FAIL"
            print(f"{mark}  round {row['rounds']}  {row['id']}")
    seconds = time.perf_counter() - start
    passed = [r for r in rows if r["passed"]]
    summary = {
        "problems": len(rows),
        "passed": len(passed),
        "pass_rate": round(len(passed) / len(rows), 3),
        "first_try": sum(1 for r in passed if r["rounds"] == 1),
        "repaired": sum(1 for r in passed if r["rounds"] > 1),
        "seconds": round(seconds, 1),
        "passed_ids": sorted(r["id"] for r in passed),
        "rows": rows,
    }
    if verbose:
        print(f"\nPassed {summary['passed']}/{summary['problems']} "
              f"({summary['pass_rate']:.0%}): {summary['first_try']} first try, "
              f"{summary['repaired']} after repair, in {summary['seconds']} s")
    return summary


FIELDS = ["timestamp_utc", "stage", "description", "model", "problems", "passed", "pass_rate",
          "first_try", "repaired", "max_rounds", "seconds", "temperature", "seed",
          "reproducible_with_previous_run"]


def same_results(run_a, run_b):
    """True if every problem passed or failed the same way, in the same round, in both runs."""
    def outcome(run):
        return [(r["id"], r["passed"], r["rounds"]) for r in run["rows"]]
    return outcome(run_a) == outcome(run_b)


def report(summary, stage, description, previous=None):
    """Append one row to the results CSV. Pass the previous run's summary to record
    whether both runs gave the same result for every problem (pass/fail and round)."""
    row = {
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        "stage": stage,
        "description": description,
        "model": MODEL,
        "problems": summary["problems"],
        "passed": summary["passed"],
        "pass_rate": summary["pass_rate"],
        "first_try": summary["first_try"],
        "repaired": summary["repaired"],
        "max_rounds": MAX_ROUNDS,
        "seconds": summary["seconds"],
        "temperature": OPTIONS.get("temperature", ""),
        "seed": OPTIONS.get("seed", "none"),
        "reproducible_with_previous_run": ("" if previous is None else
                                           "YES" if same_results(previous, summary) else "NO"),
    }
    new_file = not CSV_PATH.exists()
    with CSV_PATH.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        writer.writerow(row)
    for key in FIELDS[3:]:
        print(f"{key}: {row[key]}")
    print(f"Row added to {CSV_PATH.name}")
