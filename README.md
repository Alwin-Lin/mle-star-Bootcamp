# Agent Harness Bootcamp (MLE-STAR × CS329A)

Curriculum, starter code, and evaluation harness for an 8-week, beginner-friendly bootcamp where learners build an autonomous **AI agent harness** that writes, verifies, and refines Python solutions to competitive programming problems.

Built on the **MLE-STAR** (*Search and Targeted Refinement*, NeurIPS 2025) pipeline and designed as an accessible, no-prerequisites, hands-on on-ramp to the core inference-time ideas of **Stanford CS329A (*Self-Improving AI Agents*)**.

---

## Repository Layout

```text
.
├── precourse/          # Python readiness check (readiness_check.py) + warm-up primer
├── problemSet/         # Core agent harness: swappable LLM client, grader, pipeline, tests
├── finalProblemsets/   # Held-out LiveCodeBench loader, dataset provenance, sample README
├── presentations/      # Weekly slide decks (PDF / PPTX)
├── weeks/              # Updated weekly lesson plans & speaker-ready slide scripts
├── taster/             # Standalone 90-minute taster workshop & Colab demo notebook
├── promo/              # Student/funder one-pagers and recruitment copy
├── docs/               # Internal curriculum design, CS329A takeaways, and build plan
├── .env.example        # Swappable LLM API configuration template
└── requirements.txt    # Minimal, provider-agnostic Python dependencies
```

---

## Weekly Syllabus (Linear Pipeline)

Each week adds one stage of the harness in the order data flows through it, followed by a separate evaluation and demo session.

| Session | Stage | Core Focus |
| --- | --- | --- |
| **Pre-course** | **Readiness Check** | 9-function Python check ([precourse/readiness_check.py](precourse/readiness_check.py)) & warm-up primer ([precourse/PYTHON_PRIMER.md](precourse/PYTHON_PRIMER.md)). |
| **Week 1** | **Intro & The Map** | Harness thesis (*same model, better system*), *"model is a sampler"* mental model, verification thesis (CS329A), and first live API call. |
| **Week 2** | **Coder** | Reliable model calls via the swappable adapter ([problemSet/llm_client.py](problemSet/llm_client.py)), structured output, `DEBUG_MODE`, and zero-shot baseline (`coder()`). |
| **Week 3** | **Benchmarker & Verifiers** | Safe execution (`AC / WA / TLE / MLE / RE` in [problemSet/run_cases.py](problemSet/run_cases.py)), Verifier Spectrum, and a Weak Verifier (`generate_unit_tests()`) with failure taxonomy. |
| **Week 4** | **The Feedback Loop** | Constraint-aware verdict feedback (`build_feedback()`), capped retries (`retry_loop()`), and tracking improvements vs. zero regressions. |
| **Week 5** | **Refiner I — Best-of-N** | Parallel sampling (`best_of_n()`), **LLM-as-a-Judge** (`llm_judge()`), Weak vs. Oracle verifiers, and **Accuracy vs. API Calls** cost efficiency. |
| **Week 6** | **Refiner II — Targeted Ablation** | MLE-STAR block ablation (`refine()`): stub one code block at a time to locate bottlenecks and refine only the weak component. |
| **Week 7** | **Assemble the Harness** | Wire all stages in [problemSet/integration_starter.py](problemSet/integration_starter.py) with **Dynamic Complexity Routing**, readable run traces, and peer-authored Problem 10. |
| **Week 8** | **Where This Goes Next** | Frontier concepts (no new build): self-improvement flywheel (STaR/RL), evolutionary coding agents (AlphaEvolve), and tool-use / Deep Research agents. |
| **Eval Session** | **Honest Eval & Demos** *(own date)* | Held-out LiveCodeBench evaluation across ≥3 runs (mean ± variance + API-call efficiency + honest failure analysis) and live walkthroughs. |

### Slide Decks (`presentations/`)

* **Week 1:** [week01_FromScriptsToSystems.pdf](presentations/week01_FromScriptsToSystems.pdf) *(updated outline in [weeks/WEEK01_SLIDES.md](weeks/WEEK01_SLIDES.md))*
* **Week 2:** [week02_FromStrategyToImplementation.pdf](presentations/week02_FromStrategyToImplementation.pdf)
* **Week 3:** [week03_RunningTheMachine.pdf](presentations/week03_RunningTheMachine.pdf)
* **Week 4:** [week04_Milestone1Coder.pdf](presentations/week04_Milestone1Coder.pdf)
* **Week 5:** [week05_Milestone2Benchmark.pdf](presentations/week05_Milestone2Benchmark.pdf)
* **Week 6:** [week06_Deck.pptx](presentations/week06_Deck.pptx)
* **Week 7:** [week07_Deck.pptx](presentations/week07_Deck.pptx)
* **Week 8:** [week08_PipelineEvaluation.pptx](presentations/week08_PipelineEvaluation.pptx)

---

## Quickstart

### 1. Run the offline self-test (no API key or extra packages needed)

```bash
python problemSet/test_harness.py
```

### 2. Configure your swappable LLM API

All pipeline code routes through [problemSet/llm_client.py](problemSet/llm_client.py) using Python's standard library (`urllib`), so you can plug in any OpenAI-compatible provider (Groq, OpenRouter, Together, OpenAI, local Ollama) or Google AI Studio without changing course code:

```bash
cp .env.example .env
# Edit .env with your provider, base URL, API key, and model
```

### 3. Install optional packages (for held-out LiveCodeBench & Week 5 plots)

```bash
pip install -r requirements.txt
```

### 4. Run the integration pipeline

```bash
# Starter version (fill in the 3 TODOs in Week 7)
python problemSet/integration_starter.py

# Complete reference pipeline
python problemSet/integration_advanced.py
```

*(Tip: set `DEBUG_MODE = True` in [problemSet/pipeline.py](problemSet/pipeline.py) while iterating to run only the 3-problem `DEBUG_SUITE` and preserve API quotas.)*

For the held-out LiveCodeBench dataset instructions, see [finalProblemsets/DATASET.md](finalProblemsets/DATASET.md) and the exemplar deliverable in [finalProblemsets/sampleREADME.md](finalProblemsets/sampleREADME.md).

---

## Assessment Philosophy

Evaluated pass/fail on a 200-point structure at the separate Eval & Presentations session:

* **Live Walkthrough (100 pts):** Demo one successful solve and one honest failure analysis.
* **Repository & Write-up (100 pts):** Reproducible from a clean clone, clear system config, variance across ≥3 held-out runs, and truthful reporting (overfitting to visible test cases is explicitly checked; honest failure analysis is rewarded).

---

## Curriculum & Planning Docs

For instructors, TAs, and collaborators, see [docs/](docs/):
* [docs/TA_GUIDE.md](docs/TA_GUIDE.md) — **start here if you are TAing** (15-min onboarding, week-by-week playbook, troubleshooting, grading guide)
* [docs/COURSE_AT_A_GLANCE.md](docs/COURSE_AT_A_GLANCE.md) — current codebase inventory and edit map
* [docs/COURSE_REDESIGN_2026.md](docs/COURSE_REDESIGN_2026.md) — full redesign rationale and locked decisions
* [docs/CS329A_TAKEAWAYS.md](docs/CS329A_TAKEAWAYS.md) — Stanford CS329A Fall 2025 analysis and integration map
* [docs/INTERNAL_BUILD_PLAN.md](docs/INTERNAL_BUILD_PLAN.md) — owners, milestones, and master checklist
