# ============================================================
# test_harness.py — offline regression tests for the harness
# ============================================================
# Validates run_cases.py, llm_client.py, and Option B pipeline
# helpers (Weak Verifier, LLM Judge, Best-of-N, Feedback Loop)
# with ZERO network access and ZERO API keys.
#
# Usage:
#   python test_harness.py
# ============================================================

import json
import pathlib
import sys

CODE_DIR = pathlib.Path(__file__).parent
sys.path.insert(0, str(CODE_DIR))

import pipeline  # noqa: E402
import run_cases  # noqa: E402

GOOD_P1_CODE = """\
def tram_distance(n, trips):
    total = 0
    for board, exit_ in trips:
        if exit_ >= board:
            total += exit_ - board
        else:
            total += (n - board) + exit_
    return total
"""

BAD_P1_CODE = """\
def tram_distance(n, trips):
    return -999
"""


def _write_solution(code: str) -> None:
    (CODE_DIR / "solution.py").write_text(code, encoding="utf-8")


def _cleanup() -> None:
    sol = CODE_DIR / "solution.py"
    if sol.exists():
        sol.unlink()
    pipeline.set_backend(None)
    pipeline.reset_api_calls()


def test_correct_solution_scores_1() -> None:
    _write_solution(GOOD_P1_CODE)
    result = run_cases.run_cases(1)
    assert result["score"] == 1.0, (
        f"Expected score 1.0 for correct tram_distance, got {result['score']}.\n"
        f"Failures: {result.get('failures')}"
    )


def test_wrong_solution_gets_wa_or_re() -> None:
    _write_solution(BAD_P1_CODE)
    result = run_cases.run_cases(1)
    reasons = {f["reason"] for f in result.get("failures", [])}
    assert "WA" in reasons or "RE" in reasons, (
        f"Expected WA or RE verdict for wrong solution, got: {result}"
    )


def test_run_custom_cases_weak_verifier() -> None:
    synthetic_tests = [
        {"name": "wrap_around", "args": [], "kwargs": {"n": 5, "trips": [[1, 3], [4, 2]]}, "expected": 5},
        {"name": "empty", "args": [5, []], "kwargs": {}, "expected": 0},
    ]
    good = run_cases.run_custom_cases(GOOD_P1_CODE, "tram_distance", synthetic_tests)
    bad = run_cases.run_custom_cases(BAD_P1_CODE, "tram_distance", synthetic_tests)
    assert good["score"] == 1.0 and good["passed"] == 2, f"Unexpected good weak score: {good}"
    assert bad["score"] == 0.0 and bad["passed"] == 0, f"Unexpected bad weak score: {bad}"


def test_option_b_pipeline_helpers_offline() -> None:
    pipeline.SLEEP_SECS = 0
    pipeline.reset_api_calls()

    # 1. Weak verifier unit test generation (JSON mode)
    fake_tests = json.dumps({
        "tests": [
            {"name": "t1", "args": [], "kwargs": {"n": 5, "trips": [[1, 3], [4, 2]]}, "expected": 5},
            {"name": "t1_dup", "args": [], "kwargs": {"n": 5, "trips": [[1, 3], [4, 2]]}, "expected": 5},
            {"name": "t2", "args": [4, [[4, 1]]], "kwargs": {}, "expected": 1},
        ]
    })
    pipeline.set_backend(lambda prompt, temp, json_mode: fake_tests)
    tests = pipeline.generate_unit_tests(1, n_tests=5)
    assert len(tests) == 2, f"Expected 2 deduplicated tests, got {tests}"

    # 2. Best-of-N with Weak Verifier picks good candidate without touching oracle for selection
    samples = iter([f"```python\n{BAD_P1_CODE}\n```", f"```python\n{GOOD_P1_CODE}\n```"])
    pipeline.set_backend(lambda prompt, temp, json_mode: next(samples))
    res_weak = pipeline.best_of_n(1, n=2, verifier="weak", unit_tests=tests)
    assert res_weak["score"] == 1.0 and res_weak["api_calls"] == 2, f"Unexpected weak BoN: {res_weak}"

    # 3. Best-of-N with LLM-as-a-Judge
    judge_calls = iter([
        f"```python\n{BAD_P1_CODE}\n```",
        f"```python\n{GOOD_P1_CODE}\n```",
        json.dumps({"choice": 1, "reason": "Candidate 1 handles circular wrap-around."}),
    ])
    pipeline.set_backend(lambda prompt, temp, json_mode: next(judge_calls))
    res_judge = pipeline.best_of_n(1, n=2, verifier="judge")
    assert res_judge["score"] == 1.0 and res_judge["api_calls"] == 3, f"Unexpected judge BoN: {res_judge}"

    # 4. Feedback loop tracks improvement & zero regressions
    retry_calls = iter([f"```python\n{GOOD_P1_CODE}\n```"])
    pipeline.set_backend(lambda prompt, temp, json_mode: next(retry_calls))
    res_retry = pipeline.retry_loop(1, BAD_P1_CODE, 0.0)
    assert res_retry["score"] == 1.0 and res_retry["improved"] is True and res_retry["regressed"] is False

    # 5. Report builder includes API calls & improved/regressed summary
    report = pipeline.build_report_text([{
        "problem_id": 1,
        "title": "Tram Stops",
        "initial_score": 0.0,
        "final_score": 1.0,
        "phase_used": "retry",
        "api_calls": 2,
        "duration_seconds": 1.0,
    }])
    assert "Calls" in report and "+1 improved / -0 regressed" in report


if __name__ == "__main__":
    try:
        test_correct_solution_scores_1()
        print("PASS  correct solution -> score 1.0")

        test_wrong_solution_gets_wa_or_re()
        print("PASS  wrong solution   -> WA/RE")

        test_run_custom_cases_weak_verifier()
        print("PASS  run_custom_cases (Weak Verifier subprocess)")

        test_option_b_pipeline_helpers_offline()
        print("PASS  Option B helpers (Weak Verifier, LLM Judge, Best-of-N, Retry, Report)")

        print("\nAll harness tests passed.")
    finally:
        _cleanup()
