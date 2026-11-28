# TA Handbook — Agent Harness Bootcamp (MLE-STAR × CS329A)

**Welcome!** This is your single-read guide to running the 8-week **Agent Harness Bootcamp** (+ separate Eval & Demo session). You should be able to read this in ~15 minutes and know what we teach, how the code works, what breaks in live sessions, and how we grade.

---

## 1. The Course in 60 Seconds

- **Audience:** General, **non-CS students** — no CS degree, no ML prerequisites, mixed laptops (including low-end machines or browser-only via Google Colab).
- **Format:** 8 weekly online sessions (~90 min each) + 1 separate **Eval & Presentations** session on its own date.
- **What students build:** One autonomous **AI agent harness** in plain Python that reads a competitive programming problem, writes code, runs it against tests, reads verdicts (`AC / WA / TLE / MLE / RE`), and improves its own code until it passes.
- **Intellectual spine:** Combines **MLE-STAR** (*Search & Targeted Refinement*, NeurIPS 2025) with simplified, hands-on inference-time labs from **Stanford CS329A (*Self-Improving AI Agents*, Fall 2025)** — zero model training, zero GPUs, zero Docker, zero cloud console.
- **Grading:** 200-point structure (100 Live Walkthrough + 100 Reproducible Repo & README), graded **simple Pass/Fail**. We reward **honesty and reproducibility**, not inflated numbers.

---

## 2. How to Teach This Audience (3 Rules That Matter Most)

1. **Protect the one mental model — skip LLM internals.**
   - Teach: **"The model is a sampler, not an oracle."** Ask it twice and you get two different plausible answers. That single idea explains why models can be confidently wrong (W4), why Best-of-N works (W5), and why a verifier is essential (W3).
   - **Skip entirely:** tokens, embeddings, attention, weights, gradients, probability math.
2. **Teach *why* code is the domain ("verification is the bottleneck").**
   - Self-improvement only works where the agent can automatically check its own work. Code is runnable and checkable — *that* is why we use competitive programming, not because we're training LeetCode grinders.
3. **Keep energy on the loop, not syntax.**
   - Narrate the AI's mistakes warmly — a failure is the setup for the fix, never an embarrassment. If someone struggles with Python syntax, point them to [`precourse/PYTHON_PRIMER.md`](../precourse/PYTHON_PRIMER.md) and keep the class moving on the *try → check → fix* rhythm.

---

## 3. Your First 15 Minutes (Before Week 1)

Run these commands from the repo root to verify your own environment:

```bash
# 1. Confirm the offline test suite passes (needs zero API keys or extra packages)
python problemSet/test_harness.py

# 2. Copy the API config template and plug in whichever provider the cohort uses
cp .env.example .env
# Edit .env (LLM_PROVIDER, LLM_BASE_URL, LLM_API_KEY, LLM_MODEL)

# 3. Install optional packages (needed for LiveCodeBench held-out loader & W5 plots)
pip install -r requirements.txt
```

### Pre-Course Student Triage (`precourse/`)

Before Week 1, students complete [`precourse/readiness_check.py`](../precourse/readiness_check.py) (9 tiny functions, 13 crash-safe checks) following [`precourse/HANDOUT.md`](../precourse/HANDOUT.md). Each student returns a two-line summary (`RESULT | Name | score/13 | BAND` + `REVIEW | topics`).

| Score | Band | Your Action (see [`precourse/INSTRUCTOR_GUIDE.md`](../precourse/INSTRUCTOR_GUIDE.md)) |
| --- | --- | --- |
| **11–13** | `READY` | Good to go for Week 1. |
| **7–10** | `MOSTLY READY` | Admit; point them to the flagged sections in [`precourse/PYTHON_PRIMER.md`](../precourse/PYTHON_PRIMER.md). |
| **4–6** | `NEEDS A WARM-UP` | Admit + assign the primer + invite to optional pre-course office hours. |
| **0–3** | `LET'S GET YOU READY` | Reach out 1-on-1; primer + a quick warm-up call before Week 1. |

> **Tip:** Scan all `REVIEW | ...` lines together. If half the cohort misses `dictionaries` or `edge cases`, do a 5-minute group recap rather than 10 separate 1-on-1s.

---

## 4. Codebase Map (What Each File Actually Does)

You don't need to memorize every line — just know where each piece lives:

| File | Role in the Course | Key Things to Know as TA |
| --- | --- | --- |
| [`problemSet/llm_client.py`](../problemSet/llm_client.py) | **Swappable API Port** (W1–W7) | Stdlib-only (`urllib`) `ask_llm()` adapter. Supports any OpenAI-compatible endpoint (Groq, OpenRouter, Together, OpenAI, local Ollama), Google AI Studio REST, or a `mock` backend. Built-in **wait → retry → optional fallback** + automatic `get_api_calls()` counter. |
| [`problemSet/run_cases.py`](../problemSet/run_cases.py) | **The Verifier / Grader** (W3+) | Two functions: `run_cases(problem_id)` grades `solution.py` against hidden Oracle tests (`AC/WA/TLE/MLE/RE` + time/memory); `run_custom_cases(code, fn_name, cases)` runs LLM-generated Weak Verifier tests in an isolated subprocess. |
| [`problemSet/pipeline.py`](../problemSet/pipeline.py) | **Core Harness Engine** (W2–W6) | Contains all stages: `coder()` (W2), `generate_unit_tests()` (W3 Weak Verifier), `retry_loop()` + `build_feedback()` (W4 Feedback Loop, tracks `improved`/`regressed`), `llm_judge()` + `best_of_n()` (W5 — supports `oracle`, `weak`, `judge`), `refine()` (W6 MLE-STAR block ablation), and report writers (`build_report_text`, `save_report`). Has `DEBUG_MODE` / `DEBUG_SUITE = [1, 2, 9]`. |
| [`problemSet/problem_set.py`](../problemSet/problem_set.py) | **Teaching Problem Bank** | 9 curated problems + slot 10 for peer-authored problem. **Problems 7–8** are multi-block (designed for Week 6 ablation). **Problem 9 (*Brackets Balance*)** has a string-literal twist so models reliably fail shot 1 and get rescued by Week 4/7. |
| [`problemSet/problem_10_template.py`](../problemSet/problem_10_template.py) | **Peer-Authored Problem 10** (W7) | Teams fill in `PROBLEM_10` (`title`, `description`, `examples`, `function_name`, `hidden_cases`) and hand it to the next team on the rotation list. Validated with `python problemSet/run_cases.py 10`. |
| [`problemSet/integration_starter.py`](../problemSet/integration_starter.py) | **Week 7 Student Starter** | 3 TODOs: run `coder()`, implement **Dynamic Complexity Routing** (`score == 1.0` → stop; `>= 2` blocks → `refine()`; else → `retry_loop()`), and return the summary dict with `api_calls`. |
| [`problemSet/integration_advanced.py`](../problemSet/integration_advanced.py) | **Week 7 Reference Solution** | Working end-to-end reference you can use when debugging student submissions or running live demos. |
| [`problemSet/test_harness.py`](../problemSet/test_harness.py) | **Offline Smoke Test** | Verifies `run_cases`, `run_custom_cases`, and all Option B helpers offline via `set_backend()`. Run this whenever a student thinks "the harness is broken." |
| [`finalProblemsets/lcb_loader.py`](../finalProblemsets/lcb_loader.py) | **Held-Out Eval Loader** | Loads the LiveCodeBench held-out parquet (not in Git; download instructions in [`finalProblemsets/DATASET.md`](../finalProblemsets/DATASET.md)). |
| [`finalProblemsets/sampleREADME.md`](../finalProblemsets/sampleREADME.md) | **Gold-Standard Exemplar** | Show students this in Week 7/8 — demonstrates 3-run variance, Accuracy-vs-API-Calls table, overfitting disclosure, and honest failure analysis. |

---

## 5. Week-by-Week TA Playbook

> **Important note on legacy slide decks (`presentations/`):** The PDFs/PPTXs in [`presentations/`](../presentations/) still carry last cohort's old week numbering (e.g., old W2 had reliable calls, old W3 had the feedback loop, old W4 was Coder, old W5 was Benchmarker, old W6 combined Best-of-N + ablation). The table below tells you which existing deck maps to each new linear week until all decks are rebuilt. Week 1's updated script is already ready in [`weeks/WEEK01_SLIDES.md`](../weeks/WEEK01_SLIDES.md).

### Week 1 — Intro & The Map
- **Goal:** Install the harness thesis (*2% → 12%* same-model swing), the *"sampler, not oracle"* model, and why verification makes code the ideal self-improving domain.
- **Materials:** [`weeks/WEEK01_SLIDES.md`](../weeks/WEEK01_SLIDES.md) (primary script), [`presentations/week01_FromScriptsToSystems.pdf`](../presentations/week01_FromScriptsToSystems.pdf) (visual reference).
- **Hands-on win:** Every student configures one API key and gets **one successful `ask_llm()` response** before leaving.
- **Watch out for:** Students stuck on API key sign-up or local Python installs. Keep a backup Colab link and a shared temporary fallback key ready so nobody leaves Week 1 blocked.

### Week 2 — Stage 1: The Coder
- **Goal:** Make reliable, structured LLM calls (`ask_llm()` wait → retry → fallback + JSON/code extraction) and run a zero-shot (`n=1`) baseline via `coder()`.
- **Materials:** Fold old `week02` (structured output) + `week04` (Coder) into `problemSet/llm_client.py` & `pipeline.py`.
- **Hands-on win:** Run `coder()` on `DEBUG_SUITE` (`[1, 2, 9]`), record zero-shot baseline score & `api_calls`, and write 2–3 sentences describing *why* failing attempts broke.
- **Watch out for:** Students forgetting to set `DEBUG_MODE = True` during testing and burning through free-tier rate limits. Reinforce the `DEBUG_MODE` habit here!

### Week 3 — Stage 2: Benchmarker & The Verifier Spectrum *(CS329A HW2 Upgrade)*
- **Goal:** Execute AI code safely (`run_cases.py`, verdicts `AC/WA/TLE/MLE/RE`; explain Docker in 1 slide as production sandboxing without installing it). Introduce the **Verifier Spectrum** (LLM-as-a-Judge → Weak Verifier → Oracle) and build/audit a Weak Verifier (`generate_unit_tests()`).
- **Materials:** Old `week05` (Benchmarker) + `run_cases.py` + `generate_unit_tests()` in `pipeline.py`.
- **Hands-on win:** Students generate 3–5 JSON unit tests for 2–3 problems, run them via `run_custom_cases()` against a known-good solution, and label at least one bad synthetic test with HW2's 3 plain-language buckets:
  1. *Missed a subtle rule* (edge case / tie-breaker)
  2. *Guessed the output instead of tracing the steps* (flawed mental simulation)
  3. *Copied a similar classic problem from memory* (overgeneralization)
- **Watch out for:** Students feeling confused when a synthetic test fails a *correct* solution — celebrate that moment! That's the exact lesson of Weak Verifiers.

### Week 4 — Stage 3: The Feedback Loop
- **Goal:** Feed verdicts & timing/input bounds back to the model (`build_feedback()` + `retry_loop()`) so it fixes its own failures. Teach **Problem #14's TLE stall** (why bare "try again" fails without timing/bounds).
- **Materials:** Old `week03` (Running the Machine) + `retry_loop()` in `pipeline.py`.
- **Hands-on win:** Watch Problem 9 (*Brackets Balance*) fail on shot 1 (missing the quotes carve-out) and get fixed on retry. Point out `improved` vs. `regressed` — keeping `best_score` via the verifier guarantees **0 regressions**, unlike unverified self-critique.
- **Watch out for:** If a stronger model happens to solve Problem 9 on shot 1 during your live demo, temporarily use a smaller model (or remove the hint in the prompt) so students actually see a failure → fix cycle.

### Week 5 — Stage 4: Refiner I — Best-of-N, Judges & Cost Efficiency *(CS329A HW1 + HW2 Upgrade)*
- **Goal:** Connect Week 1's *"sampler"* model to parallel test-time compute (`best_of_n()` with $N=3\text{–}5$). Compare **5 strategies** on `DEBUG_SUITE`:
  1. Zero-shot (`1` call)
  2. Feedback Loop (`≤3` calls)
  3. Best-of-3 + **LLM-as-a-Judge** (`llm_judge()`, `4` calls, no execution)
  4. Best-of-3 + **Weak Verifier** (Week 3's JSON unit tests, `4` calls)
  5. Best-of-3 + **Oracle Verifier** (`3` calls — `pass@3` upper bound)
- **Materials:** First half of old `week06` + `best_of_n()` / `llm_judge()` in `pipeline.py`.
- **Hands-on win:** Plot **Accuracy vs. API Calls** and discuss which technique gives the biggest gain per API call under free-tier limits.
- **Watch out for:** Long runtimes if students bump `N` too high. Keep `N = 3` and `DEBUG_MODE = True` during class.

### Week 6 — Stage 5: Refiner II — Targeted Ablation *(MLE-STAR Core)*
- **Goal:** When whole-file rewrites stall, use MLE-STAR **block ablation** (`split_blocks()`, `stub_block()`, `refine()`) on multi-block Problems 7–8 to locate the highest-impact block and refine *only* that block.
- **Materials:** Second half of old `week06` + `refine()` in `pipeline.py`.
- **Hands-on win:** Inspect the ablation impact table and see targeted block refinement beat blind whole-file retries.
- **Optional stretch:** If a student has 2 providers configured in `.env`, let them try **2-Model Fusion** (generate with primary + fallback, let the verifier pick the winner).

### Week 7 — Stage 6: Assemble the Harness
- **Goal:** Wire everything together in [`problemSet/integration_starter.py`](../problemSet/integration_starter.py) using **Dynamic Complexity Routing** (1 call if already `AC`; multi-block → `refine()`; single-block → `retry_loop()` / `best_of_n()`). Inspect the readable trace in `integration_report.txt` / `.json` (`api_calls`, `phase_used`, `improved/regressed`).
- **Materials:** Old `week07` + `integration_starter.py` + `problem_10_template.py`.
- **Two 5-min concept asides:** (1) Single strong harness first vs. multi-agent graphs; (2) 1-slide **MCP** concept (what it is — no server build).
- **Logistics (TA-owned):** Assign the **Problem 10 peer-rotation** (Team A writes `PROBLEM_10` for Team B, etc.) and remind teams to validate their problem with `python problemSet/run_cases.py 10` before handing it off.

### Week 8 — Where This Goes Next
- **Goal:** **No new code.** Zoom out to connect students' finished harnesses to the rest of Stanford CS329A:
  1. **The Self-Improvement Flywheel (STaR / RL):** Verified `AC` traces become training data for smarter models.
  2. **Evolutionary Code Agents (*AlphaEvolve*, *CodeMonkeys*):** Scaling Week 6's targeted refinement to full repos and kernels.
  3. **Beyond Code (CS329A HW3 Deep Research & Tool Routing):** Showing how the same routing + decomposition + iterative refinement loop powers web-search & research agents.
  4. **Open Hard Problems:** Long-horizon tasks, memory, and domains without cheap verifiers.
- **Last 15 min:** Walk through [`finalProblemsets/sampleREADME.md`](../finalProblemsets/sampleREADME.md) and confirm everyone has the held-out dataset ready ([`finalProblemsets/DATASET.md`](../finalProblemsets/DATASET.md)) for the Eval Session.

### Separate Eval & Presentations Session (Own Date)
- **Format:** Each student/team gives a short live walkthrough (1 successful solve + 1 honest failure analysis) and submits their GitHub repo + README.

---

## 6. Live-Session Troubleshooting Cheat Sheet

| Symptom | Likely Cause | Fast Fix |
| --- | --- | --- |
| `HTTP 429` or long hang during class | Free-tier rate limit hit across the whole class | Have students set `DEBUG_MODE = True` (`[1, 2, 9]`), increase `SLEEP_SECS = 4`, or plug a backup key into `LLM_FALLBACK_*` in `.env`. Worst case: demo from a pre-captured run or `LLM_PROVIDER=mock`. |
| `ModuleNotFoundError: No module named 'problem_set'` | Running from repo root without path or wrong CWD | Run `python problemSet/integration_starter.py` (all scripts add `CODE_DIR` to `sys.path`), or `cd problemSet` first. |
| `extract_code()` returns empty string `""` | Model answered with prose only or weird fences | Check raw `ask_llm()` output; remind model to output Python code or JSON `{"code": "..."}`. |
| `run_cases.py` returns `RE` on `import solution` | Syntax error or missing function name in generated code | Show the student the `failures[0]["got"]` traceback — that's a great live teaching moment for `RE` verdicts! |
| `lcb_loader.py` fails to find parquet | The 233 MB parquet isn't committed to Git | Follow [`finalProblemsets/DATASET.md`](../finalProblemsets/DATASET.md) (or distribute a pre-sliced held-out subset if bandwidth is tight). |
| Student's laptop can't install Python | Locked-down Chromebook / school laptop | Move them to **Google Colab** (upload `problemSet/` files or clone repo in cell 1). `llm_client.py` needs zero extra pip installs. |

---

## 7. Grading & Evaluation Guide (Pass / Fail)

We use the **200-point structure** as a checklist, graded **Pass / Fail** (no leaderboard or fine-grained point chasing):

### Deliverable 1 — Live Walkthrough (100-pt structure)
- **Passes if:** The student walks through their working harness, demonstrates **1 real solve**, and explains **1 real failure** honestly (verdict + *why* it failed, not just "the AI was dumb").

### Deliverable 2 — Repository & README (100-pt structure)
Check against [`finalProblemsets/sampleREADME.md`](../finalProblemsets/sampleREADME.md):
- **Reproducible:** Clean repo (no committed `.env` or API keys!), clear setup steps, documented system config (provider/model, retries, `N`, timeout).
- **Honest held-out evaluation:** Results reported on the held-out LiveCodeBench slice across **≥3 repeated runs** (mean ± spread), plus **total/average API calls per problem**.
- **Anti-overfitting check:** If a student reports 100% with zero explanation, or only reports scores on visible teaching problems (`problemSet/`), ask them to re-run on the held-out set and disclose the gap.
- **Honest failure analysis:** At least 1–2 unsolved problems analyzed clearly (verdict + failure category, e.g., TLE complexity limit or HW2's weak-verifier mismatch).

**Rule of thumb for Pass/Fail:** *"We would rather pass a 55% solver with a reproducible repo and an honest failure breakdown than a suspicious 95% score nobody can reproduce."*

---

## 8. Further Reading (If You Want Full Context)

- [`docs/COURSE_AT_A_GLANCE.md`](COURSE_AT_A_GLANCE.md) — technical audit of every file in the repo
- [`docs/COURSE_REDESIGN_2026.md`](COURSE_REDESIGN_2026.md) — full rationale and locked curriculum decisions
- [`docs/CS329A_TAKEAWAYS.md`](CS329A_TAKEAWAYS.md) — exact mapping from Stanford CS329A Fall 2025 HW1–HW3
- [`docs/INTERNAL_BUILD_PLAN.md`](INTERNAL_BUILD_PLAN.md) — roles, open decisions, and build checklist
- [`taster/FACILITATOR_GUIDE.md`](../taster/FACILITATOR_GUIDE.md) — 90-min taster run-of-show (great reference for the warm, plain-language facilitation tone)
