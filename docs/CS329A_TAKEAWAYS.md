# What We Can Take From Stanford CS329A (Self-Improving AI Agents)

**Internal memo · for the curriculum team · August 2026** *(updated Nov 28, 2026 after inspecting Fall 2025 course site + HW1–HW3 repos)*

> **✅ Decisions taken (Nov 28 — Option B, Simplified):**
> 1. **Positioning:** Keep **"inspired by / accessible version of CS329A"** in promo and Week 1.
> 2. **Hands-on Option B upgrade (beyond framing):** Inspecting the real Fall 2025 HW1–HW3 repos revealed that **all three CS329A homeworks are 100% inference-time Python notebooks (zero RL training, zero GPUs).** We are adopting simplified, non-CS-friendly versions of HW1's **Best-of-N + Accuracy-vs-API-Calls + improvement/regression tracking** and HW2's **Verifier Spectrum (LLM-as-a-Judge + Weak Verifier / LLM-generated unit tests + 3-bucket test-failure taxonomy)** directly inside our CP pipeline.
> 3. **Keep our unique MLE-STAR edge:** CS329A HW1–HW3 do *not* teach component-level block ablation (`split_blocks` / `stub_block`). Week 6 retains MLE-STAR ablation alongside optional 2-model fusion (HW3 Part 2c).
> 4. **Keep the API port open:** All weeks talk through one thin, swappable `llm_client.py` adapter (`ask_llm()`) while we shop around for the best provider/model fit.
> 5. **Week 8 → "Where This Goes Next"** (self-improvement flywheel, AlphaEvolve, HW3 Deep Research/tools as concepts); honest eval + demos stay at a **separate eval session on its own date**.

---

## What's actually inside CS329A (Fall 2025 primary sources)

**Stanford CS329A — "Self-Improving AI Agents"** (Autumn 2025, Aakanksha Chowdhery & Azalia Mirhoseini) pairs 20 graduate seminar lectures with **3 inference-time Python notebook assignments** and a group research project:

- **Course site (`cs329a.stanford.edu/index.html`):** Test-time compute scaling (L2) → Robust/Weak verification (L3) → Execution feedback / RLEF / ReAct (L4) → Multi-step planning & tree search (L5) → Train-time RL / STaR / DAPO (L6) → Open-ended evolution / AlphaEvolve (L7) → Deep Research (L8) → SWE agents / CodeMonkeys / KernelBench (L13) → Memory (L14) → Long-horizon evals (L17).
- **HW1 (`cs329a-homework1-fall2025-public`, AIME25 math):** Zero-shot baseline → Majority Voting ($N=1..16$) → Best-of-N with Generative Reward Model / LLM Judge (`LLMVoting`) → 3-call Critique + Regenerate (`SelfImprovementSystem`, tracking `improvement_count` vs. `regression_count`) → **Accuracy vs. API Calls** cost-effectiveness plot.
- **HW2 (`cs329a-homework2-fall2025-public`, HumanEval code — closest to us):** Zero-shot baseline + failure analysis → `pass@k` ($k=1,3,6,9$) → `LLMJudge` (structured JSON) → **`LLMUnitTestGenerator` ("Weak Verifiers")** audited against ground truth + **3-bucket failure taxonomy** → Oracle vs. Weak Verifier comparison. Uses `DEBUG_MODE = True` and Docker/subprocess sandboxing.
- **HW3 (`cs329a-homework3-fall2025-public`, Multi-LM Tool-Use & Deep Research):** 4 external APIs + Pydantic API router → parallel Query Decomposition + 3-model Fusion → Iterative `<sub-query>`/`<final_answer>` loop → **Dynamic Complexity Routing** → Deep Research agent + cheap-LLM QA grader.

---

## The two big ideas to anchor the course

1. **"Verification is the bottleneck" (Week 1):** Self-improvement compounds only in domains with cheap, reliable verifiers (math and code). Competitive programming gives us an oracle verifier (hidden test cases), turning our loop into a real small-scale self-improving system.
2. **The Verifier Spectrum & Compute Efficiency (Weeks 3–5, from HW1 & HW2):** Our old engine (`pipeline.py`) queried hidden tests directly during refinement and lacked standalone Best-of-N. Adding HW2's **LLM-as-a-Judge** + **Weak Verifiers (3–5 LLM-generated JSON unit tests)** and HW1's **Accuracy vs. API Calls** plot closes both gaps using plain Python and small $N=3\text{–}5$.

---

## Concrete techniques adopted vs. skipped (Option B)

| From CS329A | Source | Where it fits for us | Cost | Status |
| --- | --- | --- | --- | --- |
| **Verifier framing / "verification is the bottleneck"** | L1, L3 | Week 1 framing + promo | ~0 | **Adopt** |
| **Verifier Spectrum + Weak Verifiers** (3–5 LLM-generated JSON unit tests + 3-bucket failure taxonomy) | HW2 Q2–Q3 | **Week 3** (Benchmarker + mini Weak-Verifier audit) & **Week 5** (compare Judge vs. Weak vs. Oracle) | Low | **Adopt (simplified)** |
| **Improvements vs. Regressions tracking** | HW1 Q4 | **Week 4** (Feedback Loop — proves why a verifier prevents regressions) | ~0 | **Adopt** |
| **Standalone Best-of-N (`k=3..5`) + LLM Judge + Accuracy-vs-API-Calls plot** | HW1 Q2–Q5, HW2 Q2 | **Week 5** (`best_of_n()`, `llm_judge()`, `api_calls` counter) & **Eval Session** | Low | **Adopt (scaled to N=3–5)** |
| **`DEBUG_MODE` subset toggle** | HW2, HW3 | **Week 2+** (protects free/budget API quotas during dev) | ~0 | **Adopt** |
| **Dynamic Complexity Routing** | HW3 Part 3 | **Week 7** (explicitly name & tune `integration_starter.py`'s branching) | ~0 | **Adopt (light)** |
| **Multi-Model Fusion** | HW3 Part 2c | **Week 6/7** (concrete version of optional Ensembling when ≥2 providers are plugged in) | Low | **Optional stretch** |
| **Self-improvement flywheel, AlphaEvolve, Deep Research / tools, Memory** | L6–L17, HW3 Part 4 | **Week 8** ("Where This Goes Next" — concepts & examples, no new build) | ~0 | **Concept only** |
| **Docker sandbox (`Dockerfile.sandbox`)** | HW2 | **Week 3** (1-slide production concept only; keep subprocess + timeout) | — | **Skip install** |
| **4 external APIs (Google CSE, Polygon, Wolfram, Weather)** | HW3 Part 1 | Breaks non-CS setup simplicity; keep CP/LiveCodeBench domain | — | **Skip** |
| **AIME25 math dataset, $N=16$, Conda packaging** | HW1–HW3 | Heavy parsing/quotas/setup friction for non-CS students | — | **Skip** |
| **Actual RL / post-training / fine-tuning / robotics** | L6, L19 | Needs compute & ML prerequisites | — | **Skip (concept in W8)** |

---

## Assessment framing

CS329A accepts project shapes that are **evaluation datasets, reliability studies, or benchmark hill-climbing**. Our separate Eval Session frames the student deliverable in that exact vocabulary — *"running a reliability & compute-efficiency study on your own harness"* (held-out LiveCodeBench across ≥3 runs for variance, total/average API calls, shown-vs-held-out overfitting check, and HW2-style honest failure analysis).

## Sources

- [Stanford CS329A — course site](https://cs329a.stanford.edu/index.html)
- [HW1: Test-Time Compute Scaling](https://github.com/stanford-cs329a/cs329a-homework1-fall2025-public)
- [HW2: Code Generation & Verification](https://github.com/stanford-cs329a/cs329a-homework2-fall2025-public)
- [HW3: Multi-LM Tool-Use & Deep Research](https://github.com/stanford-cs329a/cs329a-homework3-fall2025-public)
