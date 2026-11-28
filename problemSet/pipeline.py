# ============================================================
# pipeline.py — shared pipeline utilities (Option B · 2026)
# ============================================================
# All helpers shared across the 8-week Agent Harness Bootcamp:
#   - Swappable LLM access via llm_client.py (provider kept open)
#   - Oracle grader dispatch (run_cases.py) + Weak Verifier
#     (LLM-generated unit tests, inspired by CS329A HW2)
#   - Coder (W2), Feedback Loop w/ regression tracking (W4),
#     Refiner I: Best-of-N + LLM Judge (W5, CS329A HW1/HW2),
#     Refiner II: MLE-STAR Block Ablation (W6)
#   - Report writers with API-call tracking (W7 & Eval)
# ============================================================

import datetime
import json
import pathlib
import re
import subprocess
import sys
import time
from typing import Optional

CODE_DIR = pathlib.Path(__file__).parent
sys.path.insert(0, str(CODE_DIR))

from problem_set import PROBLEMS, get_prompt  # noqa: F401, E402 (re-exported)
from llm_client import (  # noqa: F401, E402 (re-exported)
    active_model_label,
    ask_llm as _ask_llm_raw,
    get_api_calls,
    parse_json_output,
    reset_api_calls,
    set_backend,
)
from run_cases import get_function_name, run_custom_cases  # noqa: E402

# ── Configuration ─────────────────────────────────────────────
SLEEP_SECS    = 2      # light pacing between calls on free tiers
NUM_VARIANTS  = 3      # Best-of-N / ablation sample budget (keep small for free tiers)
REFINE_ROUNDS = 2
MAX_RETRIES   = 2
DEBUG_MODE    = False  # set True during dev to run only DEBUG_SUITE (CS329A HW2/HW3 habit)
DEBUG_SUITE   = [1, 2, 9]

REPORT_JSON_FILE = str(CODE_DIR / "integration_report.json")
REPORT_TEXT_FILE = str(CODE_DIR / "integration_report.txt")
SOLUTION_FILE    = str(CODE_DIR / "solution.py")

BLOCK_MARKER = re.compile(r"#\s*──\s*BLOCK:\s*(\w+)\s*──")


# ── LLM and harness helpers ───────────────────────────────────

def ask_llm(prompt: str, *, temperature: float = 0.7, json_mode: bool = False) -> str:
    """Call the configured LLM via the swappable llm_client adapter and return text."""
    return _ask_llm_raw(prompt, temperature=temperature, json_mode=json_mode)["text"]


def extract_code(raw: str) -> str:
    """Extract Python code from structured JSON (preferred) or ```python fences (fallback)."""
    if not raw:
        return ""
    parsed = parse_json_output(raw)
    if isinstance(parsed, dict) and isinstance(parsed.get("code"), str):
        return parsed["code"].strip()
    match = re.search(r"```python\s*(.*?)```", raw, re.DOTALL)
    if match:
        return match.group(1).strip()
    match = re.search(r"```\s*(.*?)```", raw, re.DOTALL)
    if match:
        return match.group(1).strip()
    match = re.search(r"(def \w+\(.*)", raw, re.DOTALL)
    return match.group(1).strip() if match else ""


def run_and_score(problem_id: int) -> dict:
    """Run solution.py against the Oracle (hidden) test suite via run_cases.py."""
    try:
        proc = subprocess.run(
            [sys.executable, str(CODE_DIR / "run_cases.py"), str(problem_id)],
            capture_output=True, text=True, timeout=120,
        )
        return json.loads(proc.stdout)
    except Exception as e:
        return {
            "score": 0.0, "passed": 0, "total": 10,
            "failures": [{"case": "harness", "reason": "RE", "got": str(e)}],
        }


def score_code_oracle(problem_id: int, code: str) -> dict:
    """Write candidate code to solution.py and grade it against hidden cases."""
    if not code:
        return {"score": 0.0, "passed": 0, "total": 0, "failures": []}
    with open(SOLUTION_FILE, "w", encoding="utf-8") as f:
        f.write(code)
    return run_and_score(problem_id)


def split_blocks(code: str) -> dict:
    blocks = {"_preamble": ""}
    current_name = "_preamble"
    current_lines = []
    for line in code.split("\n"):
        match = BLOCK_MARKER.search(line)
        if match:
            blocks[current_name] = "\n".join(current_lines)
            current_name = match.group(1)
            current_lines = [line]
        else:
            current_lines.append(line)
    blocks[current_name] = "\n".join(current_lines)
    return blocks


def join_blocks(blocks: dict) -> str:
    pieces = [blocks.get("_preamble", "")]
    for name, content in blocks.items():
        if name == "_preamble":
            continue
        pieces.append(content)
    return "\n".join(pieces)


def stub_block(name: str, content: str) -> str:
    lines = content.split("\n")
    marker = lines[0]
    indent = "    "
    for line in lines[1:]:
        stripped = line.lstrip()
        if stripped:
            indent = line[: len(line) - len(stripped)]
            break
    return f"{marker}\n{indent}pass  # ablated"


def build_feedback(data: dict) -> str:
    """Turn structured verdicts into constraint-aware feedback (fixes Problem #14 TLE stall)."""
    failures = data.get("failures", [])
    tle = [f for f in failures if f.get("reason") == "TLE"]
    wa  = [f for f in failures if f.get("reason") == "WA"]
    re_ = [f for f in failures if f.get("reason") == "RE"]
    parts = []
    if tle:
        timing = "\n".join(
            f"  Case {f['case']}: {f.get('input_size', '?')}, "
            f"took {f['time_ms']} ms (limit {f['limit_ms']} ms)"
            for f in tle[:3]
        )
        parts.append(
            f"TIME LIMIT EXCEEDED on {len(tle)} case(s). "
            f"Your answers were CORRECT but too slow:\n{timing}\n"
            f"Your approach is likely O(n²). Use a faster algorithm or "
            f"data structure (dict/set lookup, single-pass)."
        )
    if wa:
        wa_lines = "\n".join(
            f"  Case {f['case']}: expected {f.get('expected')}, "
            f"got {f.get('got')}"
            for f in wa[:3]
        )
        parts.append(f"WRONG ANSWER on {len(wa)} case(s):\n{wa_lines}")
    if re_:
        re_lines = "\n".join(
            f"  Case {f['case']}: {str(f.get('got', ''))[:200]}"
            for f in re_[:2]
        )
        parts.append(f"RUNTIME ERROR on {len(re_)} case(s):\n{re_lines}")
    return "\n\n".join(parts) if parts else "Unknown failure."


# ── PHASE 1: Coder (Week 2) ───────────────────────────────────

def coder(problem_id: int, *, temperature: float = 0.7) -> dict:
    """Generate an initial solution from the LLM and score it."""
    calls_before = get_api_calls()
    raw  = ask_llm(get_prompt(problem_id), temperature=temperature)
    code = extract_code(raw)
    if not code:
        return {
            "code": "", "score": 0.0, "passed": 0, "total": 0,
            "api_calls": get_api_calls() - calls_before,
        }
    data = score_code_oracle(problem_id, code)
    return {
        "code":      code,
        "score":     data["score"],
        "passed":    data["passed"],
        "total":     data["total"],
        "api_calls": get_api_calls() - calls_before,
    }


# ── WEAK VERIFIER & LLM-AS-A-JUDGE (Weeks 3 & 5 · CS329A HW2) ─

def generate_unit_tests(problem_id: int, n_tests: int = 5) -> list:
    """Ask the LLM to write synthetic JSON unit tests from the problem statement alone.

    Returns a deduplicated list of dicts:
        [{"name": str, "args": list, "kwargs": dict, "expected": Any}, ...]
    """
    prob = PROBLEMS[problem_id]
    fn_name = get_function_name(problem_id)
    prompt = (
        f"You are a careful Python unit test designer.\n"
        f"Generate {n_tests} diverse unit tests (basic + edge cases) for `{fn_name}`.\n\n"
        f"PROBLEM: {prob['title']}\n{prob['description']}\n{prob.get('examples', '')}\n\n"
        f"Return ONLY a JSON object with a single key `tests` containing a list of objects:\n"
        f'{{"tests": [{{"name": "basic_case", "args": [], "kwargs": {{}}, "expected": ...}}]}}\n'
        f"Use `args` (list) and/or `kwargs` (object) matching `{fn_name}`'s exact parameter names."
    )
    raw = ask_llm(prompt, temperature=0.3, json_mode=True)
    parsed = parse_json_output(raw)
    if isinstance(parsed, dict):
        items = parsed.get("tests", [])
    elif isinstance(parsed, list):
        items = parsed
    else:
        return []

    seen = set()
    clean = []
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            continue
        args = item.get("args", [])
        kwargs = item.get("kwargs", {})
        if not isinstance(args, list) or not isinstance(kwargs, dict):
            continue
        if "expected" not in item:
            continue
        key = (json.dumps(args, sort_keys=True), json.dumps(kwargs, sort_keys=True))
        if key in seen:
            continue
        seen.add(key)
        clean.append({
            "name":     str(item.get("name") or f"test_{i + 1}"),
            "args":     args,
            "kwargs":   kwargs,
            "expected": item["expected"],
        })
    return clean[:n_tests]


def llm_judge(problem_id: int, candidates: list) -> dict:
    """LLM-as-a-Judge (CS329A HW2 Q2b): pick the best candidate index without running code.

    Returns {"choice": int | None, "reason": str}.
    """
    if not candidates:
        return {"choice": None, "reason": "No candidates provided."}
    prob = PROBLEMS[problem_id]
    formatted = "\n\n".join(
        f"--- Candidate {i} ---\n```python\n{c}\n```"
        for i, c in enumerate(candidates)
    )
    prompt = (
        f"You are an expert code reviewer. Pick the single most likely correct solution "
        f"(0 to {len(candidates) - 1}) for the problem below. Do NOT rewrite the code.\n\n"
        f"PROBLEM: {prob['title']}\n{prob['description']}\n{prob.get('examples', '')}\n\n"
        f"{formatted}\n\n"
        f'Return ONLY JSON: {{"choice": <int index or null>, "reason": "<one sentence>"}}'
    )
    raw = ask_llm(prompt, temperature=0.2, json_mode=True)
    parsed = parse_json_output(raw)
    if not isinstance(parsed, dict):
        return {"choice": 0, "reason": "Judge output unparseable; defaulted to candidate 0."}
    choice = parsed.get("choice")
    if isinstance(choice, int) and 0 <= choice < len(candidates):
        return {"choice": choice, "reason": str(parsed.get("reason", ""))}
    return {"choice": None, "reason": str(parsed.get("reason", "No valid choice."))}


# ── REFINER I: Best-of-N across the Verifier Spectrum (Week 5) ─

def best_of_n(
    problem_id: int,
    n: int = NUM_VARIANTS,
    *,
    verifier: str = "oracle",
    unit_tests: Optional[list] = None,
    temperature: float = 0.7,
) -> dict:
    """Sample N independent candidates and select the winner via the chosen verifier.

    verifier:
      - "oracle": run each candidate against hidden tests (upper bound / pass@N)
      - "weak":   run each candidate against LLM-generated unit tests (no hidden tests!),
                  then evaluate the chosen winner on hidden tests for honest scoring
      - "judge":  ask llm_judge() to pick one candidate without execution,
                  then evaluate the chosen winner on hidden tests for honest scoring
    """
    if verifier not in {"oracle", "weak", "judge"}:
        raise ValueError("verifier must be 'oracle', 'weak', or 'judge'")

    calls_before = get_api_calls()
    prompt = get_prompt(problem_id)
    candidates = []
    for _ in range(n):
        code = extract_code(ask_llm(prompt, temperature=temperature))
        if code:
            candidates.append(code)
        if SLEEP_SECS:
            time.sleep(SLEEP_SECS)

    if not candidates:
        return {
            "code": "", "score": 0.0, "passed": 0, "total": 0,
            "verifier": verifier, "n_samples": n,
            "api_calls": get_api_calls() - calls_before,
        }

    chosen_code = candidates[0]
    selection_note = ""

    if verifier == "oracle":
        best_data = {"score": -1.0, "passed": 0, "total": 0}
        for code in candidates:
            data = score_code_oracle(problem_id, code)
            if data["score"] > best_data["score"]:
                best_data = data
                chosen_code = code
            if best_data["score"] == 1.0:
                break
        final_data = best_data
    elif verifier == "weak":
        tests = unit_tests if unit_tests is not None else generate_unit_tests(problem_id)
        fn_name = get_function_name(problem_id)
        best_weak = -1.0
        for code in candidates:
            weak_res = run_custom_cases(code, fn_name, tests)
            if weak_res["score"] > best_weak:
                best_weak = weak_res["score"]
                chosen_code = code
        selection_note = f"weak_score={best_weak:.2f} on {len(tests)} synthetic tests"
        final_data = score_code_oracle(problem_id, chosen_code)
    else:  # verifier == "judge"
        verdict = llm_judge(problem_id, candidates)
        idx = verdict["choice"] if verdict["choice"] is not None else 0
        chosen_code = candidates[idx]
        selection_note = f"judge chose #{idx}: {verdict['reason']}"
        final_data = score_code_oracle(problem_id, chosen_code)

    return {
        "code":           chosen_code,
        "score":          final_data["score"],
        "passed":         final_data["passed"],
        "total":          final_data["total"],
        "verifier":       verifier,
        "n_samples":      n,
        "selection_note": selection_note,
        "api_calls":      get_api_calls() - calls_before,
    }


# ── REFINER II: MLE-STAR Block Ablation (Week 6) ──────────────

def refine(problem_id: int, initial_code: str, initial_score: float) -> dict:
    """Run the MLE-STAR block-ablation + targeted refinement loop."""
    calls_before = get_api_calls()
    blocks = split_blocks(initial_code)
    block_names = [n for n in blocks if n != "_preamble"]

    if len(block_names) < 2:
        return {
            "code":      initial_code,
            "score":     initial_score,
            "skipped":   True,
            "reason":    "single-block",
            "api_calls": 0,
        }

    best_blocks = dict(blocks)
    best_score  = initial_score

    for round_num in range(1, REFINE_ROUNDS + 1):
        impacts = {}
        for name in block_names:
            ablated = dict(best_blocks)
            ablated[name] = stub_block(name, best_blocks[name])
            data = score_code_oracle(problem_id, join_blocks(ablated))
            impacts[name] = best_score - data["score"]

        ranked = sorted(impacts, key=lambda n: (-impacts[n], n))
        target = ranked[(round_num - 1) % len(ranked)]

        current_code = join_blocks(best_blocks)
        for _ in range(1, NUM_VARIANTS + 1):
            prompt = (
                f"You are refining one component of a competitive "
                f"programming solution.\n\n"
                f"PROBLEM: {PROBLEMS[problem_id]['title']}\n"
                f"{PROBLEMS[problem_id]['description']}\n\n"
                f"CURRENT FULL SOLUTION:\n```python\n{current_code}\n```\n\n"
                f"YOUR TASK:\n"
                f"Rewrite ONLY the block labeled `# ── BLOCK: {target} ──`. "
                f"Keep the marker line. Do not modify other blocks.\n\n"
                f"OUTPUT: a single ```python block with just the new block "
                f"contents, starting with the marker line."
            )
            raw  = ask_llm(prompt)
            code = extract_code(raw)
            if not code:
                time.sleep(SLEEP_SECS)
                continue

            new_parts = split_blocks(code)
            if target not in new_parts:
                time.sleep(SLEEP_SECS)
                continue

            candidate = dict(best_blocks)
            candidate[target] = new_parts[target]
            data = score_code_oracle(problem_id, join_blocks(candidate))
            if data["score"] > best_score:
                best_score  = data["score"]
                best_blocks = candidate
            time.sleep(SLEEP_SECS)

        if best_score == 1.0:
            break

    final_code = join_blocks(best_blocks)
    with open(SOLUTION_FILE, "w", encoding="utf-8") as f:
        f.write(final_code)

    return {
        "code":      final_code,
        "score":     best_score,
        "skipped":   False,
        "improved":  best_score > initial_score,
        "regressed": best_score < initial_score,
        "api_calls": get_api_calls() - calls_before,
    }


# ── FEEDBACK LOOP: Whole-solution retry (Week 4) ──────────────

def retry_loop(problem_id: int, initial_code: str,
               initial_score: float) -> dict:
    """Whole-solution retry with constraint-aware TLE/WA/RE feedback.

    Tracks whether the loop improved or regressed relative to initial_score
    (CS329A HW1 Q4). Because we keep `best_score` via the verifier, regressions
    stay at 0.
    """
    calls_before = get_api_calls()
    best_code, best_score = initial_code, initial_score

    for _ in range(MAX_RETRIES):
        data = score_code_oracle(problem_id, best_code)
        if data["score"] == 1.0:
            return {
                "code":      best_code,
                "score":     1.0,
                "skipped":   False,
                "improved":  1.0 > initial_score,
                "regressed": False,
                "api_calls": get_api_calls() - calls_before,
            }

        feedback = build_feedback(data)
        prompt = get_prompt(problem_id) + (
            f"\n\nPREVIOUS ATTEMPT HAD ISSUES:\n{feedback}\n\n"
            "Output the corrected function in a single ```python block."
        )
        raw  = ask_llm(prompt)
        code = extract_code(raw)
        if not code:
            time.sleep(SLEEP_SECS)
            continue

        data = score_code_oracle(problem_id, code)
        if data["score"] > best_score:
            best_score = data["score"]
            best_code  = code
        time.sleep(SLEEP_SECS)

    return {
        "code":      best_code,
        "score":     best_score,
        "skipped":   False,
        "improved":  best_score > initial_score,
        "regressed": best_score < initial_score,
        "api_calls": get_api_calls() - calls_before,
    }


# ── Report builders (Week 7 & Eval Session) ───────────────────

def build_report_text(results: list) -> str:
    lines = []
    lines.append("=" * 76)
    lines.append("  INTEGRATION REPORT — Agent Harness Milestone 4")
    lines.append(f"  Generated: {datetime.datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"  Model:     {active_model_label()}")
    lines.append("=" * 76)
    lines.append("")
    lines.append(
        f"  {'#':<3}  {'Problem':<22}  {'Coder':>6}  →  {'Final':>6}  "
        f"{'Δ':>6}  {'Phase':<10}  {'Calls':>5}  {'Time':>6}"
    )
    lines.append("  " + "-" * 72)

    for r in results:
        delta = r["final_score"] - r["initial_score"]
        delta_str = f"+{delta:.2f}" if delta > 0.005 else (
            "  0.00" if abs(delta) < 0.005 else f"{delta:+.2f}"
        )
        calls = r.get("api_calls", 0)
        lines.append(
            f"  P{r['problem_id']:<2}  {r['title']:<22}  "
            f"{r['initial_score']:>5.2f}   →  {r['final_score']:>5.2f}  "
            f"{delta_str:>6}  {r['phase_used']:<10}  "
            f"{calls:>5}  {r['duration_seconds']:>5.0f}s"
        )

    lines.append("  " + "-" * 72)

    agg_init    = sum(r["initial_score"] for r in results) / len(results)
    agg_final   = sum(r["final_score"] for r in results) / len(results)
    perfect     = sum(1 for r in results if r["final_score"] == 1.0)
    improved    = sum(1 for r in results if r["final_score"] > r["initial_score"] + 0.005)
    regressed   = sum(1 for r in results if r["final_score"] < r["initial_score"] - 0.005)
    total_calls = sum(r.get("api_calls", 0) for r in results)
    avg_calls   = total_calls / len(results)
    total_t     = sum(r["duration_seconds"] for r in results)

    lines.append("")
    lines.append(f"  Aggregate:        {agg_init:.3f}  →  {agg_final:.3f}")
    lines.append(f"  Problems at 1.00: {perfect} / {len(results)}")
    lines.append(f"  Improved / Regr:  +{improved} improved / -{regressed} regressed")
    lines.append(f"  API calls:        {total_calls} total ({avg_calls:.1f} avg / problem)")
    lines.append(f"  Total runtime:    {total_t:.0f}s ({total_t / 60:.1f} min)")
    lines.append("=" * 76)
    return "\n".join(lines)


def save_report(results: list, suite: list) -> None:
    agg_init    = sum(r["initial_score"] for r in results) / len(results)
    agg_final   = sum(r["final_score"] for r in results) / len(results)
    perfect     = sum(1 for r in results if r["final_score"] == 1.0)
    improved    = sum(1 for r in results if r["final_score"] > r["initial_score"] + 0.005)
    regressed   = sum(1 for r in results if r["final_score"] < r["initial_score"] - 0.005)
    total_calls = sum(r.get("api_calls", 0) for r in results)

    report_json = {
        "suite":             suite,
        "results":           results,
        "aggregate_initial": round(agg_init, 3),
        "aggregate_final":   round(agg_final, 3),
        "perfect_count":     perfect,
        "improved_count":    improved,
        "regressed_count":   regressed,
        "total_api_calls":   total_calls,
        "avg_api_calls":     round(total_calls / len(results), 2),
        "total_problems":    len(results),
        "model":             active_model_label(),
        "timestamp":         datetime.datetime.now().isoformat(timespec="seconds"),
    }
    with open(REPORT_JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(report_json, f, indent=2)

    text = build_report_text(results)
    print("\n\n" + text)
    with open(REPORT_TEXT_FILE, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"\n  Saved → {REPORT_JSON_FILE}")
    print(f"  Saved → {REPORT_TEXT_FILE}")
