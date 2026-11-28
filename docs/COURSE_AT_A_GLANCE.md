# Course At-a-Glance — Current State & Planned Changes

**Purpose:** a single, detailed-but-scannable map of the course *as it actually exists in the repo today*, and *exactly what changes under the approved Option B (CS329A × MLE-STAR) redesign*, grounded in the real code (`llm_client.py`, `pipeline.py`, `run_cases.py`, `problem_set.py`, `lcb_loader.py`).

> **Status (Nov 28, 2026):** Option B outline approved — implementing the swappable API port (`llm_client.py`) and lightweight Option B helpers (`best_of_n()`, `llm_judge()`, `generate_unit_tests()`, `run_custom_cases()`, `api_calls` + regression tracking) while keeping the provider choice open during API shopping.

---

## 1. What the course actually is (in one picture)

Students build one autonomous pipeline that solves programming problems and reports honestly on itself. It is assembled over 8 weeks as four components:

```
  ┌─ CODER ──────┐   ┌─ BENCHMARKER ─┐   ┌─ REFINER ─────────┐   ┌─ INTEGRATION ─┐
  │ ask model →  │ → │ run vs hidden │ → │ ablate blocks +   │ → │ compose all + │
  │ extract code │   │ tests → AC/WA │   │ best-of-N variants│   │ write report  │
  └──────────────┘   │ /TLE/MLE/RE   │   │ OR retry w/ feedbk│   └───────────────┘
     (Wk 4)          └───────────────┘   └───────────────────┘      (Wk 7)
                        (Wk 5)              (Wk 6)
```

Two separate problem banks feed it:

- **Teaching set — `problemSet/`** (9 built-in problems + a peer-authored 10th). Curated so specific lessons land: two problems are block-structured for the ablation lesson; one (Brackets Balance) is designed so the model reliably fails first, then the Refiner fixes it.
- **Held-out set — `finalProblemsets/`** (LiveCodeBench, loaded by `lcb_loader.py`). The "real" benchmark used for honest final evaluation.

---

## 2. The repo as it stands (file inventory)

| File | What it is | Verdict |
| --- | --- | --- |
| `problemSet/pipeline.py` | The engine: LLM access, grader dispatch, Coder / Refiner / Retry phases, report writers | **Update** (model client, extraction) |
| `problemSet/problem_set.py` | The 9 teaching problems + Problem 10 slot + `get_prompt()` | **Keep** (light) |
| `problemSet/run_cases.py` | The grader: runs a solution vs hidden cases, classifies AC/TLE/MLE/WA/RE | **Keep** |
| `problemSet/test_harness.py` | Offline self-test of the grader (no network) | **Keep** |
| `problemSet/integration_starter.py` | Student version of Milestone 4 (3 TODOs to fill) | **Keep** (light) |
| `problemSet/integration_advanced.py` | Complete reference integration | **Keep** (light) |
| `problemSet/problem_10_template.py` | Template for the peer-authored problem | **Keep** |
| `finalProblemsets/lcb_loader.py` | Loads/normalizes the LiveCodeBench held-out set | **Keep** |
| `finalProblemsets/DATASET.md` | How to obtain the 233 MB parquet | **Keep** (revisit delivery — build-plan D5) |
| `finalProblemsets/sampleREADME.md` | Example student deliverable ("Team Nullptr") | **Update** (new eval story exemplar) |
| `presentations/week01–08` | The 8 lecture decks (PDF/PPTX) | **Update** (per week, Section 3) |
| `requirements.txt` | Pins only `google-generativeai==0.8.3` | **Replace** |
| `README.md` | Course overview + syllabus + milestone architecture | **Update** |

---

## 3. Week-by-week at a glance (NEW linear sequence)

**The restructure:** map + vocabulary + mental model in Week 1, then walk the pipeline start-to-end. This is the "what moved around" view — the right-hand column shows where each week's content came from in the old numbering.

| Wk | New stage | What students do | Moved from / CS329A Option B |
| --- | --- | --- | --- |
| 1 | **Intro & the Map** | Goal, vocabulary, full pipeline diagram, *"the model samples, it doesn't know"*, verification thesis (CS329A), 1 live API call. | Old W1 + CS329A L1/L3 framing |
| 2 | **Coder** | Swappable reliable API call (`llm_client.py`: wait + retry + fallback + `api_calls`) + structured output + `DEBUG_MODE`; zero-shot baseline + failure notes. | Old W4 + old W2 + CS329A HW2 Q1 |
| 3 | **Benchmarker & Verifiers** | Safe execution (`run_cases.py`, AC/WA/TLE/MLE/RE) + **Verifier Spectrum** + tiny Weak Verifier (3–5 LLM JSON unit tests) + 3-bucket failure taxonomy. | Old W5 + **CS329A HW2 Q3 (simplified)** |
| 4 | **The Feedback Loop** | Verdict + constraints → feedback → retry (`retry_loop()`); track **improvements vs. regressions**. | Old W3 + **CS329A HW1 Q4** |
| 5 | **Refiner I — Best-of-N & Judges** | Sample $N=3\text{–}5$ (`best_of_n()`); compare 1-shot vs. Feedback Loop vs. **LLM Judge** vs. **Weak Verifier** vs. **Oracle**; plot **Accuracy vs. API Calls**. | Split from old W6 + **CS329A HW1 Q2–Q5 & HW2 Q2** |
| 6 | **Refiner II — Targeted Ablation** | MLE-STAR block ablation (`refine()`): fix one block at a time. *Optional:* 2-model fusion. | Split from old W6 (our unique edge) + opt. HW3 2c |
| 7 | **Assemble the Harness** | Compose all stages with **Dynamic Complexity Routing** + readable trace (`api_calls`, `phase_used`, failures) + 1-slide MCP/multi-agent check. | Old W7 + **CS329A HW3 Part 3** |
| 8 | **Where This Goes Next** | Self-improvement flywheel (STaR/RL), AlphaEvolve/CodeMonkeys, HW3 Deep Research & tools (concepts only). | Old W8 + CS329A L6–L17 & HW3 |
| + | **Eval & Presentations** | Held-out run (≥3 runs variance + API-call efficiency + HW2 failure analysis); live demos; pass/fail rubric. | Separate session, own date |

**Net moves:** reliable-calls/structured-output (old W2) → merged into the Coder (W2); the feedback loop (old W3) → moved down to W4 where it's actually built; the Refiner (old W6) → split into two weeks (best-of-N, then ablation); everything else keeps its place but is renamed around the pipeline.

---

## 4. The engine under the hood (what's actually implemented)

Reading `pipeline.py` and `run_cases.py`, here's the real state — useful because some things the redesign "adds" are already here, and some dated bits are load-bearing.

**Already good (keep and reframe, don't rebuild):**
- **Best-of-N refinement** — `refine()` runs `REFINE_ROUNDS=2` × `NUM_VARIANTS=3`, keeping a variant only if it scores higher. That's best-of-N with a verifier already.
- **Ablation** — `split_blocks()` / `stub_block()` blank out one `# ── BLOCK: name ──` at a time to measure each block's impact. Clever and genuinely on-method (MLE-STAR).
- **Constraint-aware feedback** — `build_feedback()` already tells the model *"TIME LIMIT EXCEEDED… your approach is likely O(n²)…"* with real timings. The "Problem #14 fix" largely exists in the reference engine (the student sample repo just didn't use it).
- **A real grader** — `run_cases.py` measures time (`perf_counter`) and memory (`tracemalloc`), classifies **AC/TLE/MLE/WA/RE**, and reports the first failing cases. Solid; keep as-is.
- **Peer-authored Problem 10** — teams write a problem for the next team; dynamic dispatch via `function_name`. Nice pedagogy; keep.

**Dated (the real change surface):**
- **Single provider, pinned model** — `import google.generativeai`, `MODEL = "gemma-4-27b-it"`, key from `GEMINI_API_KEY`. This is the swap to a provider-agnostic call with Gemini (AI Studio) default + Groq fallback.
- **`ask_llm()` is a bare call** — `return _llm.generate_content(prompt).text`, no timeout/retry; only a blanket `SLEEP_SECS=4`. This is the timeout source; fix is the simple wait + `if`-retry.
- **`extract_code()` is fence regex** — `re.search(r"```python\s*(.*?)```", …)`. Swap to structured output (keep the regex as a fallback).

---

## 5. Assessment & problem banks

- **Grading (200 pts):** Live presentation (100) + Repository/README (100). Rewards reproducibility and *honest* reporting; penalizes overfitting to visible cases. → Under the update this is assessed at the **separate eval/presentation session**, and the README exemplar (`sampleREADME.md`) is refreshed to the variance-across-runs story.
- **Teaching set (`problemSet/`):** 9 problems now; Problems 7–8 are block-structured (for ablation), Problem 9 (Brackets Balance) is the integration set-piece (model fails first, Refiner rescues), Problem 10 is peer-authored.
- **Held-out set (`finalProblemsets/`):** LiveCodeBench via `lcb_loader.py`; the honest final number. Parquet is 233 MB and not in the repo (delivery = build-plan D5).

---

## 6. The target course (after changes), in one paragraph

Same four-component engine and both problem banks, reframed as *"you build an agent harness"* and positioned as an accessible, non-postgrad take on Stanford CS329A's big ideas — now sequenced as a **linear walk through the pipeline**. Week 1 is the map: goal, vocabulary, the full pipeline diagram, and the one mental model (*the model samples, it doesn't know* — which makes best-of-N make sense without teaching how LLMs work). Then each week adds one stage in data-flow order: Coder (W2, with the reliable call + structured output) → Benchmarker (W3) → Feedback Loop (W4) → Refiner as best-of-N then ablation (W5–6) → Assemble the Harness (W7). Week 8 is "Where This Goes Next" (the flywheel); honest evaluation and student presentations are a separate session. Provider-agnostic, hosted, no cloud setup, runs on any laptop.

---

## 7. Exactly what I'll change, file by file (for sign-off)

**Nothing below happens until you approve.** Ordered by priority.

**Code (Option B — simplified & provider-agnostic)**
1. `requirements.txt` — drop the single pinned `google-generativeai==0.8.3`; keep minimal provider-agnostic setup while shopping for the API provider.
2. `problemSet/llm_client.py` *(new)* — thin, swappable `ask_llm()` adapter (wait → retry → optional fallback hook, optional JSON parsing, automatic `api_calls` counter, supports any OpenAI-compatible / Gemini / Groq / mock backend).
3. `problemSet/pipeline.py` →
   - Route `ask_llm()` through `llm_client.py`; add `DEBUG_MODE` subset toggle.
   - Add lightweight Option B helpers: `generate_unit_tests()` (Weak Verifier), `llm_judge()`, and `best_of_n()`.
   - Track `api_calls` + `improvements`/`regressions` in reports; keep `refine()`, `retry_loop()`, and ablation logic intact.
4. `problemSet/run_cases.py` — keep existing hidden-test grader untouched; add a small `run_custom_cases(code, fn_name, cases)` helper for Week 3/5 Weak Verifier tests.
5. `problemSet/integration_starter.py` & `integration_advanced.py` — log `api_calls` and label TODO 2 explicitly as **Dynamic Complexity Routing**.
6. `problem_set.py`, `problem_10_template.py`, `lcb_loader.py` — **no logic changes**.

**Content**
4. `README.md` — update syllabus table to the **new linear sequence** (Section 3), model/setup steps, harness + CS329A framing.
5. `presentations/` decks — the biggest effort, and the resequence changes **which deck holds what**. Content to relocate: old W2's reliable-calls/structured-output → into the **W2 Coder** deck; old W3's feedback-loop → into the **W4** deck; old W6 Refiner → split across **W5 (best-of-N)** and **W6 (ablation)**; build the new **W1 map/vocab/mental-model** deck. Done one week at a time; the existing deck *content* is largely reusable, it mostly moves.
6. `finalProblemsets/sampleREADME.md` — refresh the exemplar to the variance-across-runs eval story.

**New**
7. A short "reliable call" explainer for Week 2 (a few lines of code + one slide's worth of notes).

**Untouched on purpose:** the grader, the 9 teaching problems, the ablation mechanic, best-of-N, the peer-authored Problem 10 flow, and the held-out LiveCodeBench pipeline.

---

## 8. What I recommend NOT changing (and why)

- **The grader (`run_cases.py`)** — it already does time+memory+verdict classification well.
- **The ablation + best-of-N Refiner** — it's the MLE-STAR method and CS329A's best-of-N, already implemented.
- **The teaching problem set** — carefully designed (block problems, the brackets set-piece, peer-authored P10).
- **The held-out LiveCodeBench eval** — this is the honesty backbone; keep it.
- **Constraint feedback** — already present; we just name and teach it.

The headline: this is a **light-touch code update and a content/framing refresh**, not a rewrite. The engine is in better shape than the redesign assumed.

---

## Where this fits

- Rationale & full outline: `COURSE_REDESIGN_2026.md`
- Build schedule, owners, decisions: `INTERNAL_BUILD_PLAN.md`
- CS329A influence: `CS329A_TAKEAWAYS.md`
- External copy: `promo/`
