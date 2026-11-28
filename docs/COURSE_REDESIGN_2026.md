# Course Redesign Proposal — Build an AI Agent Harness (2026 Edition)

*An update to the MLE-STAR Agentic Solver Bootcamp*

**Prepared for:** CS Equity AI curriculum review
**Date:** August 2026 *(updated Nov 28, 2026 — Option B CS329A integration + swappable API port)*
**Status:** Active design — Option B approved; API provider kept swappable while shopping

> **The thesis in one line:** the course's spine is now *"you build a harness"* — the reliable system that wraps a model and makes it actually solve problems — delivered as an update to the existing course, not a rebuild. The milestones you already have (Coder → Benchmarker → Refiner → Integration) *are* a harness assembled one piece at a time; this redesign names that, sharpens it, and modernizes the plumbing underneath. "Harness" is introduced to students in plain language — *the system you build around the AI* — with the industry term attached once, early.

> **Positioning:** an accessible, hands-on version of **Stanford CS329A (Self-Improving AI Agents)** — for learners without a CS or graduate background. After inspecting CS329A's Fall 2025 site and HW1–HW3 repos, we integrate simplified versions of its core inference-time labs (**Verifier Spectrum / Weak Verifiers, Best-of-N + LLM Judge, Accuracy-vs-API-Calls, regression tracking, Dynamic Routing**) alongside our unique **MLE-STAR block ablation**, while keeping postgrad RL/fine-tuning as Week 8 concepts.

---

## 0. Constraints this revision is built around

After discussion, the redesign is scoped to five hard constraints. Everything below respects them.

1. **Audience: general, non-CS students.** The course must assume no prior software background. Jargon, heavy frameworks, Docker installs, and fragile setups are liabilities, not features.
2. **Domain stays competitive programming.** No real-repo / SWE-bench build and no 4-API external sprawl — we keep `problemSet/` + LiveCodeBench and the verdict loop.
3. **Model access stays provider-agnostic and swappable (API port open while shopping).** All lessons call a single thin `ask_llm()` adapter (`problemSet/llm_client.py`) with wait → retry → optional fallback and automatic `api_calls` counting. No cloud/GCP console setup; we can plug in whichever free/low-cost provider (Google AI Studio, Groq, OpenRouter, Together, OpenAI-compatible endpoint, or optional Ollama) fits best without rewriting course code.
4. **Mixed / unknown student hardware.** Runs on any laptop or Google Colab — no Docker, no local GPU requirement.
5. **Simple, modular update.** Maximize reuse of existing problem sets, grader (`run_cases.py`), and ablation mechanics; add only lightweight Option B helpers (~100 lines total).

Two things follow immediately. First, the biggest lever from the previous draft — shifting to a real-repo domain — is **off the table**, so this revision drops it. Second, the model-execution layer that caused last cohort's timeouts is now treated as a **headline lesson**, not an infrastructure footnote (Section 3).

---

## 1. Why the course needs updating

The bootcamp is built on *MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement* (Nam et al., arXiv:2506.15692), June 2025, later at NeurIPS 2025. Its three ideas — **search for a strong starting solution, refine one component at a time using ablation, then ensemble** — are still good. What has dated is the *engineering scaffolding* the course teaches around them: how you get structured output, how you run the loop, how you give the model tools, how you handle failures, and how you evaluate. That layer was rebuilt across the industry between mid-2025 and mid-2026. The concepts survive; the plumbing needs replacing.

The one shift that matters most for *your* constraints: the field now separates **prompt engineering** (wording one instruction), **context engineering** (curating what the model sees), and **harness engineering** (the loop, tools, retries, fallbacks, and monitoring around the model). A widely-cited 2026 finding is that the *same model* scored 2% in one harness and 12% in another — a 6x swing from scaffolding alone. That single fact is the course's north star: it proves the harness *is* the skill, and it justifies eight weeks spent building one. It also happens to be exactly where your timeout problem lives: timeouts are a harness weakness, not a model weakness.

**A note on framing (harness as thesis, update as method).** This is an *update* — we reuse the MLE-STAR spine, the LiveCodeBench data, and the problem sets. But the update gives the course a single, nameable thing students build: an agent harness. Because the existing milestones (Coder → Benchmarker → Refiner → Integration) already assemble a harness piece by piece, adopting this framing costs almost no extra build time — it renames and sharpens what's already there. For the non-CS audience, "harness" is introduced once, in plain language ("the system that wraps the AI and makes it reliable"), then used as the through-line.

**The deeper "why" (borrowed from Stanford CS329A).** CS329A's central thesis is that AI agents can genuinely *self-improve* — but only in domains with **cheap, reliable verifiers**, because the model can generate many candidate solutions and the verifier cheaply tells which are actually good. Math and code are the canonical verifiable domains; fuzzy domains stall on human feedback. **Competitive programming is a textbook verifiable domain — the hidden test cases are the verifier.** This reframes our harness (generate → run → check → refine) as a legitimate small-scale *self-improving loop*, not merely a retry loop, and it gives the course a current, credible reason for the CP domain beyond "it's easy to grade." Two techniques CS329A highlights are **already present** in our source paper and last cohort's course — **best-of-N sampling with a verifier** (sample several times, keep what passes) and **test-driven refinement** — so we adopt CS329A's *vocabulary and framing* around them rather than adding new build work. What we take from CS329A is framing, not machinery.

---

## 2. What holds up vs. what's dated

**Holds up (keep):** the build-a-real-agent premise; the milestone progression from naive script to autonomous system; the MLE-STAR ablate-and-refine idea; and — more valuable in 2026, not less — the anti-overfitting discipline (held-out sets, honest failure analysis, rewarding truthful reporting). The FDE framing (systems orchestration over algorithm memorization) is also still right.

**Dated (swap):** fence/regex code extraction; the naive single-provider client that times out; prompt-only failure handling; single-benchmark evaluation; and the absence of any observability. Details and replacements are in Section 5.

Notably, the **Problem #14 TLE stall** documented in the current sample README — where the loop reads every "too slow" as "try again" and regenerates the same program — is not a model failure. It's a missing-context bug: the time limit and input bounds were never put in front of the model. That single example is a perfect teaching case for the whole redesign, and it's already in your materials.

---

## 3. The model-execution problem (your timeout pain) — and the fix

You saw timeouts running Gemma "via an API" last cohort and couldn't pin the cause. The usual culprits, none of which are the model itself:

- **Free-tier rate limits** — 429 responses that a naive client silently turns into hangs or retries that look like timeouts.
- **Cold starts** — serverless / hosted inference endpoints spinning up on first call.
- **Client-side timeouts on long generations** — the default HTTP timeout fires before a long completion returns.
- **One provider, no fallback** — when that provider is slow or down, the whole class is stuck.

The fix is deliberately **kept simple** (team decision): this is not a framework or a big module. In practice it's a thin wrapper around the model call —

- **Wait for the response, then check it.** Make the call, wait, and use a plain `if` to detect a failure or empty result.
- **On failure, retry a couple of times, then switch provider.** A short retry (a brief wait between attempts) covers rate-limit blips; if the primary still fails, fall back from Gemini to Groq.
- **A generous timeout and a one-line cost/quota note**, since students are on free tiers.

That's a few lines, not an abstraction — but it's still a good teaching moment (Week 2) because it names *why* last cohort's runs hung and shows the one habit that prevents it. For **mixed/unknown hardware**, the default hosted-API path works on any laptop (including Chromebooks via a browser notebook); the same call site accepts a local model (Ollama) or a Colab notebook without changing course code.

---

## 4. Proposed 8-week outline (moderate restructure, non-CS calibrated)

**The roadmap is now linear: map first, then walk the pipeline start-to-end.** Week 1 lays out the whole thing — the goal (a finished harness), the vocabulary, the full pipeline diagram, and the one mental model that makes everything later click (*the model is a sampler, not an oracle* — see below). Every week after that adds exactly one stage of the pipeline, in the order the data flows through it: Coder → Benchmarker → Feedback Loop → Refiner (best-of-N, then targeted) → Assembly. This replaces the old "foundations then milestones" split, which pre-taught concepts (reliable calls, the feedback loop) weeks before students built the stage they belonged to. Content is kept framework-light — students build the loop themselves in plain Python and only meet a framework as an optional "here's how industry writes this" epilogue. The **honest evaluation and student presentations happen at a separate eval session on its own date** (note below the table), not inside Week 8.

| Week | Stage | Core focus | Change |
| --- | --- | --- | --- |
| **1** | **Intro & the Map** | The goal, the **vocabulary**, the full **pipeline diagram**, and the mental model *"the model samples, it doesn't know"* (motivates retries & best-of-N). Verification is what makes self-improvement possible; CP is a verifiable domain (CS329A). Make 1 live call via the swappable API port. | REWRITE — now the whole map + vocab + mental model |
| **2** | **Coder** | Reliable model calls through the swappable `ask_llm()` adapter (wait + `if`-retry + optional fallback + `api_calls` tracking), structured output, and `DEBUG_MODE` subset discipline. Generate a solution (`coder()`) + zero-shot baseline failure notes (CS329A HW2 Q1). | REWRITE — absorbs reliable calls / structured output + swappable API port |
| **3** | **Benchmarker & Verifiers** | Run AI code safely (`run_cases.py`, verdicts AC/WA/TLE/MLE/RE; Docker as 1-slide concept only). **Option B (CS329A HW2):** introduce the **Verifier Spectrum** (LLM Judge vs. Weak Verifier vs. Oracle) and build a tiny `generate_unit_tests()` Weak Verifier (3–5 JSON tests) + 3-bucket test-failure taxonomy. | KEEP + [NEW] safety + Weak Verifier mini-lab |
| **4** | **The Feedback Loop** | Turn verdicts & timing/input bounds into feedback (`build_feedback()` — solves Problem #14 TLE stall); retry until it passes (`retry_loop()`). **Option B (CS329A HW1 Q4):** track **improvements vs. regressions** (why a verifier guarantees zero regressions). | REWRITE — old W3 content + regression tracking |
| **5** | **Refiner I — Best-of-N & Judges** | Sample $N=3\text{–}5$ candidates (`best_of_n()`). **Option B (CS329A HW1 + HW2):** compare 1-shot vs. Feedback Loop vs. Best-of-N with **LLM-as-a-Judge** (`llm_judge()`) vs. **Weak Verifier** vs. **Oracle Verifier**, and plot **Accuracy vs. API Calls** (compute efficiency). | UPGRADE — standalone Best-of-N + Judge + cost curve |
| **6** | **Refiner II — Targeted Ablation** | MLE-STAR block ablation (`refine()`): stub one block at a time, locate the bottleneck, refine only that block (our unique edge over CS329A). *Optional stretch:* 2-model fusion (CS329A HW3 Part 2c). | KEEP concept, modernize wiring + optional fusion |
| **7** | **Assemble the Harness** | Compose all stages in `integration_starter.py` with **Dynamic Complexity Routing** (CS329A HW3 Part 3) + lightweight readable trace (`api_calls`, `phase_used`, failures). 5-min concept asides: single-agent-first vs. multi-agent + 1-slide MCP. | REWRITE + routing framing + light observability |
| **8** | **Where This Goes Next** | Connect the finished harness to CS329A's frontier (concept only, no build): the self-improvement flywheel (STaR/RL), evolutionary coding agents (AlphaEvolve/CodeMonkeys), and HW3's tool-use / Deep Research agents. | [NEW] — concrete CS329A frontier bridge |

> **Separate eval & presentation session (own date).** Honest evaluation — running the finished harness on the held-out set and reporting results **with variance across ≥3 repeated runs**, **API-call efficiency**, and **HW2-style honest failure analysis** — plus the student **presentations/demos** happen at a dedicated session on another date, not during Week 8. Assessed pass/fail using the 200-point structure. Treat it as a ninth touchpoint on the calendar (date TBD).

> **The one mental model (Week 1), and the LLM-depth balance.** We teach exactly one idea about how the model behaves: *it is a **sampler**, not an oracle — given a prompt it produces **a** plausible answer drawn from many, so ask again and you get a different one; it isn't looking up **the** answer.* That single idea earns everything downstream: why the AI can be confidently wrong (W4), why sampling N times and keeping the checked-best one works (W5, best-of-N), and why a verifier is essential (no checker → more samples don't help). We **teach**: sampler-not-oracle, "it varies run to run," verification turns more tries into better results (optionally: temperature = how much it varies). We **skip entirely**: tokens, embeddings, attention, training, weights, probability math. Framing line: *"You don't need to know how the engine works to be a great driver — just that the car doesn't always go exactly where you point it the first time."*

Design choices that matter for a non-CS, 2-month cohort:

- **Framework-light by default.** Students write the loop in plain Python. **Google ADK** appears only as an optional appendix ("the same thing, the way a company would ship it"), never as required scaffolding — and specifically its **no-GCP path** (Gemini AI Studio key or LiteLLM to Groq/local, run locally with `adk run`), so the appendix never requires a cloud console. This is the single most important accommodation for the audience and the timeline.
- **MCP stays a concept, not a build.** Model Context Protocol is now the industry standard for connecting tools to agents, so students should *know the word and the idea* and ideally *use one pre-built MCP tool once* — but non-CS students in 8 weeks should not be authoring MCP servers. One slide + one demo, not a milestone.
- **Sandboxing is taught as a principle, kept pragmatic in practice.** "Running model-generated code is running untrusted code" is a one-lesson safety concept. Implementation can stay close to the current subprocess+timeout (with resource limits and no network) rather than adding hosted-sandbox infrastructure the students would have to provision. Good instinct, low setup burden.
- **Observability is lightweight.** Structured run logs / a simple trace file students can read — not a full Langfuse deployment. The goal is that a beginner can answer "why did this run fail?" from the trace.
- **A pre-course Python primer.** Because the audience is non-CS, students get a short, self-paced "just enough Python" primer *before* Week 1 (see `precourse/PYTHON_PRIMER.md`), scoped to exactly what the harness needs — running a script, functions, strings, lists/dicts, reading JSON, reading a traceback, calling an API. It keeps Week 1 focused on the harness idea rather than on syntax.

The MLE-STAR core (search → ablate → refine → ensemble) still runs through the milestone weeks as the intellectual spine — now sitting on plumbing that won't time out, and framed by CS329A's verification lens (Week 1) and flywheel (Week 8).

---

## 5. Swap-out table — what's replaced, and with what

| Area | Current course (2025) | Replace with (2026) | Why |
| --- | --- | --- | --- |
| Model client | Single provider (`google-generativeai==0.8.3`), naive calls | Same call, wrapped in a simple wait + `if`-retry + **Gemini → Groq fallback** (a few lines, not a framework) | Fixes last cohort's timeouts without over-engineering; no cloud setup |
| Code extraction | Regex on a ```` ```python ```` fence | Native structured output | Fence-parsing is brittle and now unnecessary |
| Failure handling | Prompt-only "try again" (causes Problem #14 TLE stall) | Put constraints/limits into context; verifier-guided retries; budget caps | The documented stall is a missing-context bug, not a model limit |
| Evaluation | Single held-out pass-rate | Same held-out set, reported **with variance across ≥3 runs** | Single numbers are gameable/noisy; variance is the 2026 standard |
| Observability | Verbose stdout | Simple structured trace students can read | Beginners must be able to debug a run; keep it lightweight |
| Tool integration | Hard-coded functions | Mention **MCP** as the standard; use one pre-built MCP tool (concept only) | Know the standard without the build cost |
| Safety | Subprocess + timeout, unframed | Same, but taught explicitly as untrusted-code execution + resource limits | Right instinct for production, minimal added setup |
| Framework | Fully hand-rolled | Hand-rolled (kept) + **optional** framework appendix | Non-CS students shouldn't fight an abstraction; still show industry practice |
| Skill framing | "Prompt engineering" | Prompt → **context** → **harness** engineering | How the discipline is taught and hired for now |

Everything in the "Current" column that isn't listed — the milestone structure, the LiveCodeBench loader (`lcb_loader.py`), the problem sets, the grading philosophy — is **kept as-is**.

---

## 6. Decisions (confirmed)

The big domain fork is closed (CP stays), and the remaining choices are now settled:

**A — Model providers: OPEN / SWAPPABLE (Nov 28 update).** Keep the API port provider-agnostic via a single thin `llm_client.py` adapter (`ask_llm()` with wait → retry → optional fallback) while we shop for the best free/low-cost provider (Google AI Studio, Groq, OpenRouter, Together, OpenAI-compatible endpoint, or Ollama). No GCP project or cloud console for any option.

**B — Local support: DECIDED.** Hosted API via the swappable adapter is the taught default. Local execution (Ollama + a small model) plugs into the same adapter as **optional reading**; no required Colab/GPU hardware floor.

**C — Framework exposure: DECIDED.** Framework-light core; **Google ADK as one optional appendix**, restricted to its **no-GCP path** (AI Studio key or LiteLLM to Groq/local, run locally). Résumé keyword without cloud setup.

**D — Evaluation depth: DECIDED.** Held-out LiveCodeBench set, reported **with variance across ≥3 repeated runs**, **Accuracy vs. API Calls** (compute efficiency), HW2-style honest failure analysis, and documented system config. Assessed pass/fail (200-pt structure) at the **separate eval & presentation session**.

**E — Ensembling: DECIDED.** Kept as an **optional** stretch goal — now concretely framed as **2-Model Fusion** (CS329A HW3 Part 2c) when two providers are plugged into `llm_client.py`.

**F — CS329A integration (Option B): DECIDED.** Adopt the "accessible version of Stanford CS329A" positioning *and* integrate simplified, non-CS-friendly Option B labs from HW1–HW3: **Weak Verifiers (LLM-generated JSON unit tests) + 3-bucket failure taxonomy** (W3), **improvements vs. regressions** (W4), **standalone `best_of_n()` + `llm_judge()` + Accuracy-vs-API-Calls plot** (W5), and **Dynamic Complexity Routing** (W7), while keeping MLE-STAR block ablation (W6).

**G — Week 8 & eval session: DECIDED.** Week 8 becomes *"Where This Goes Next"* (self-improvement flywheel, AlphaEvolve, HW3 Deep Research/tools — concepts only). Honest evaluation and student presentations happen at a **separate eval/presentation session on its own date**.

---

## 7. Two-month build plan

Sequenced so the highest-risk, highest-value pieces land first and each step unblocks the next. Assumes one curriculum developer.

**Weeks 1–2 of build (now):** ship the cheap, unblocking changes.
- Rewrite `requirements.txt` off the single pinned provider.
- Add the simple reliable-call pattern (wait + `if`-retry + Gemini→Groq fallback) — a few lines, low priority since it's trivial.
- Refresh model names and setup steps in the READMEs.
- Draft the pre-course Python primer (see build plan).

**Weeks 3–4 of build:** write the new **Week 1 map/vocab/mental-model** deck, then **Week 2 (Coder)** — reliable call + structured output + starter code.

**Weeks 5–6 of build:** **Week 3 (Benchmarker)** + safety module, **Week 4 (Feedback Loop)**, and **Week 5 (Best-of-N)** — reframe the existing refiner code; wire verdict→feedback.

**Weeks 7–8 of build:** **Week 6 (Targeted refinement / ablation)**, **Week 7 (Assemble + observability)**, **Week 8 (flywheel)**; prepare the variance-based eval + presentation materials for the separate eval session; write the optional Ollama/Colab and framework appendices; dry-run the full pipeline from a clean clone.

Reused with little/no change: milestone framing, `lcb_loader.py`, problem sets, grading philosophy, and most of the repo structure. That reuse is what makes 8 weeks realistic.

---

## 8. Open questions for the review

With A–G settled (and ownership/logistics resolved — online delivery; Yu-Jen owns design/code/infra/assessment; TA and promotion delegated), the coordination details now live in `INTERNAL_BUILD_PLAN.md`. Course-design decisions for this proposal are closed.

---

## Sources

- [MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement (arXiv:2506.15692)](https://arxiv.org/abs/2506.15692) · [NeurIPS 2025 camera-ready](https://papers.nips.cc/paper_files/paper/2025/file/a9619dd0f0d54a5cf7734add1dc38cd1-Paper-Conference.pdf)
- [Stanford CS329A — Self-Improving AI Agents (course site)](https://cs329a.stanford.edu/) · see also `CS329A_TAKEAWAYS.md` in this repo
- [Prompt vs Context vs Harness Engineering in 2026 (DEV Community)](https://dev.to/ljhao/prompt-engineering-vs-context-engineering-vs-harness-engineering-whats-the-difference-in-2026-37pb)
- [Context Engineering: A Practical Guide for AI Agents, 2026 (Sourcegraph)](https://sourcegraph.com/blog/context-engineering)
- [2026 Comparative Analysis: Coding Agent Evaluation Harnesses After SWE-bench Saturation (Applied Technology Index)](https://www.appliedtechnologyindex.com/research/2026-comparative-analysis-coding-agent-evaluation-harnesses-after-swe-bench/)
- [The MCP Ecosystem in 2026: State of the Standard (ChatForest)](https://chatforest.com/guides/mcp-ecosystem-2026-state-of-the-standard/) · [MCP 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- [The best AI agent frameworks in 2026 (LangChain)](https://www.langchain.com/resources/ai-agent-frameworks)
- [Top LLM Observability and Evaluation Platforms in 2026 (MarkTechPost)](https://www.marktechpost.com/2026/08/09/top-llm-observability-and-evaluation-platforms-in-2026-langfuse-langsmith-braintrust-arize-and-more-compared/)
