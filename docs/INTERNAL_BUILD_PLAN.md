# Internal Build Plan — Agent Harness Bootcamp (Fall 2026)

**Working document · shared with collaborators · keep this updated**

| | |
| --- | --- |
| **Course start (Cohort 1)** | **Nov 14, 2026 is now a *theoretical* peg**, not a commitment (see status) |
| **Plan written / last updated** | August 28 / **October 10, 2026** |
| **Near-term deliverable** | A self-contained **90-min taster workshop** (see `taster/`) — the thing we show at the Thanksgiving drive whether or not a cohort launches |
| **Delivery format** | Online. 8 weekly sessions + a separate eval/presentation session — *if* enough students enroll |
| **Overall status** | 🟡 **Pivot (Oct):** the launch date was always a peg for the Thanksgiving fundraising drive. Goal now = **get something out**: the taster is built and standalone. Full cohort runs only if recruitment fills. Curriculum **resequenced to a linear pipeline** (Section 8). Owners: Yu-Jen owns design/code/infra/assessment; TA + promotion still to recruit. |

> **How to use this doc:** Section 1 gets you oriented in two minutes. Section 3 is what's already decided (please don't relitigate without raising it). Section 4 is what still needs a decision — **grab one and put your name on it.** Section 6 is the dated timeline; Section 7 is the running to-do list. Owners and dates in brackets like **[OWNER?]** / **[DECIDE BY: …]** need filling in.

---

## 1. Two-minute onboarding (for collaborators new to this)

**What this is.** An 8-week, hands-on bootcamp for **general, non-CS students**. Over the course, each student builds an **AI agent harness** — the reliable system that wraps a language model and makes it solve problems on its own. Concretely: an autonomous solver that reads a competitive-programming problem, writes a program, runs it against hidden tests, reads the verdict, and refines its own code until it passes.

**What we're doing this cycle.** We are **updating** an existing bootcamp (the "MLE-STAR Agentic Solver" course, based on a 2025 research paper) to 2026 industry practice. It is an update, not a rebuild — we keep the proven 8-milestone spine and reuse most existing material. The one big reframe: the course's thesis is now explicitly *"you build a harness."* The old course already built one; we're naming it and modernizing the plumbing.

**Why the reframe matters.** In 2026, the system around an AI model matters more than the model itself — the same model can go from ~2% to ~12% success purely based on the harness. That's the whole point of the course and the pitch to students and funders.

**The three things we're actually swapping** (everything else is reuse):
1. Brittle model access → a **resilient client** (retries, timeouts, and Gemini→Groq fallback). *This fixes the timeouts that plagued the last cohort and is our #1 de-risking task.*
2. Fragile code-from-text parsing → **native structured output**.
3. A single pass/fail number → **honest evaluation with variance across repeated runs**.

**Related docs (read if you want depth):**
- `COURSE_REDESIGN_2026.md` — full rationale, the 8-week outline, the swap-out table, and all locked decisions.
- `promo/ONE_PAGER.md`, `promo/PROMO_students.md`, `promo/PROMO_funders.md` — external-facing copy (text only; graphics handled separately).
- Existing course assets live in `presentations/`, `problemSet/`, and `finalProblemsets/`.

---

## 2. Roles & owners

Fill this in first — most of the timeline assumes named owners.

| Role | Owner | Notes |
| --- | --- | --- |
| Project lead / coordinator | **Yu-Jen** | Keeps this doc current; runs weekly check-in |
| Curriculum lead (decks + lesson plans) | **Yu-Jen** | Weeks 1–8 content + Python primer |
| Code lead (starter repo + harness) | **Yu-Jen** | Milestone starters, eval harness, simple client |
| Infra / setup (keys, student environment) | **Yu-Jen** | Provider keys, setup guide, mixed-hardware testing |
| Assessment & rubric | **Yu-Jen** | 200-pt rubric, variance-eval spec, honesty grading |
| Ops / student comms | **Yu-Jen** | Scheduling, roster, student comms (course logistics) |
| Promotion / recruitment | **[DELEGATED — to assign]** | Marketing, applications, promo graphics; owns `promo/` |
| Funder / partner liaison | **[Yu-Jen or promo owner — confirm]** | Funder outreach, the ask, reporting metrics |
| Instructor / TA for delivery | **[TA — to recruit]** | Confirm before recruitment closes |

*Yu-Jen owns course design and everything except TA delivery and promotion. Two people still to bring on: a **TA** and a **promotion owner**.*

*Suggested cadence: a 30-minute weekly sync (day/time **[DECIDE?]**), plus this doc as the async source of truth.*

---

## 3. Decisions already locked ✅

These came out of the redesign discussion and are settled. Raise a flag if something forces a change, but treat these as fixed.

- **Scope:** moderate update, not a rebuild. Keep the 8-milestone spine; reuse existing dataset, problem sets, and grading philosophy.
- **Domain:** competitive programming stays (LiveCodeBench). No real-repo / SWE-bench build.
- **Audience:** general, non-CS students. No CS degree assumed.
- **Thesis / framing:** "build a harness," taught in plain language with the term introduced once, early.
- **Positioning & integration (CS329A — Option B approved Nov 28):** accessible, non-postgrad version of Stanford CS329A *plus* simplified hands-on labs from Fall 2025 HW1–HW3: **Weak Verifiers (3–5 LLM JSON unit tests) + 3-bucket failure taxonomy** (W3), **improvements vs. regressions** (W4), **standalone `best_of_n()` + `llm_judge()` + Accuracy-vs-API-Calls plot** (W5), and **Dynamic Complexity Routing** (W7), while retaining MLE-STAR block ablation (W6).
- **Week 8 + eval:** Week 8 = *"Where This Goes Next"* (self-improvement flywheel, AlphaEvolve, HW3 Deep Research/tools — concepts only). Honest evaluation (variance across ≥3 runs + API-call efficiency + honest failure analysis) + demos happen at a **separate eval/presentation session on its own date**.
- **Model access (API port kept open while shopping):** all code calls one thin, swappable `problemSet/llm_client.py` adapter (`ask_llm()` with wait → retry → optional fallback + `api_calls` counter). Provider choice stays open (Google AI Studio, Groq, OpenRouter, Together, OpenAI-compatible endpoint, or Ollama) — **no GCP project, no cloud console, no Docker**.
- **Local models:** **optional reading only** (Ollama for interested students). Not required; fallbacks cover the weakest machine.
- **Framework:** framework-light core (plain Python). **Google ADK** appears only as an *optional appendix*, restricted to its no-GCP path.
- **Evaluation:** held-out LiveCodeBench set, reported **with variance across ≥3 runs** + documented system config.
- **Ensembling:** kept as an **optional** stretch goal, not a required milestone.
- **Cost posture:** free-tier tools, no paid cloud, runs on any laptop.
- **Delivery mode:** **online** (resolves D1's format question; day/time/length still to confirm).
- **Holiday handling:** **accepted as proposed** — skip Thanksgiving weekend (Nov 28) and the Dec 26 / Jan 2 holiday period (resolves D3). Schedule in Section 8 stands.
- **Model reliability:** kept **simple** — wait for the response, `if` it failed retry then switch provider (Gemini→Groq). A few lines, not a framework; not a priority build item.
- **Python on-ramp (D4):** the hand-out is a **hands-on readiness check** (`precourse/readiness_check.py`) — students fill in 9 tiny functions, run it, and get unit-test results + a readiness band; they submit the result. The primer (`precourse/PYTHON_PRIMER.md`) becomes the *warm-up resource* assigned to anyone below READY. Instructor interpretation in `precourse/INSTRUCTOR_GUIDE.md`. (Drafted + tested.)
- **Ownership:** Yu-Jen owns design/code/infra/assessment/ops; TA and promotion delegated (see Section 2).

---

## 4. Open decisions — need an owner + a date 🟠

**Grab one, decide it, and move it up to Section 3.** Ordered roughly by how much they block other work.

**Resolved Sep 14:** D1 (delivery = online), D3 (holidays = skip as proposed), D4 (Python primer = yes), D8 (ownership assigned). Remaining:

| # | Decision needed | Why it matters / blocks | Owner | Decide by |
| --- | --- | --- | --- | --- |
| D1b | **Online session day/time + length** (format already = online) | Blocks student comms + TA scheduling | **Yu-Jen** | **by Sep 20** |
| D2 | **Cohort size**, and **recruit a TA** + **recruit a promotion owner** | Blocks recruitment target and staffing | **Yu-Jen** | **by Sep 22** |
| D5 | **Dataset delivery:** the LiveCodeBench parquet is ~233 MB and not in the repo. How do students get it (pre-download script, shared drive, subset)? | Blocks the student setup guide + Week 5 | **Yu-Jen** | **by Sep 27** |
| D6 | **Application/recruitment channel + deadline** | Blocks the recruitment timeline | **[Promo owner]** | **by Sep 27** |
| D7 | **Funding ask specifics** (cohort cost, sponsorship tiers) — fills the placeholder in the funder copy | Blocks funder outreach | **[Yu-Jen / promo owner]** | **by Sep 27** |
| D9 | **Optional Colab notebook:** build one for locked-down machines, or rely on fallbacks only? | Affects infra scope; depends on expected hardware floor | **Yu-Jen** | **by Sep 27** |
| D10 | **Eval/presentation session date** — when is the separate session (after Week 8)? | Blocks the published calendar + rubric logistics | **Yu-Jen** | **by Sep 20** |

---

## 5. Workstreams

Six parallel tracks. Each has a lead (Section 2) and a slice of the timeline (Section 6) and to-dos (Section 7).

1. **Curriculum** — rewrite/refresh Weeks 1–8 decks and lesson plans + the pre-course Python primer.
2. **Code** — starter repo: resilient client, milestone starters, eval harness, sample solution.
3. **Infra & setup** — provider keys, student setup guide, mixed-hardware testing, dataset delivery.
4. **Assessment** — 200-pt rubric, variance-eval spec, honesty/anti-overfitting grading.
5. **Ops & recruitment** — applications, scheduling, staffing, student comms.
6. **External** — funder outreach + promo finalization (graphics handled outside this doc).

---

## 6. Build timeline (now → Nov 14 launch)

Weeks are Monday-anchored. The guiding principle: **de-risk the resilient client first**, rewrite content in the middle, and keep the last ~10 days as buffer + a full dry run. Recruitment runs in parallel the whole way.

> **⏱ We are here: Sep 14 (start of S2).** Owners are now assigned (Yu-Jen + a TA and promo owner still to recruit); online delivery, holidays, and the Python primer are decided. The "resilient client" is downgraded to a trivial wait+`if` pattern, so it's no longer a de-risking centerpiece. Most urgent now: recruit the TA and promo owner, and draft content. Launch date unchanged.

| Sprint | Dates | Primary goals | Workstreams active |
| --- | --- | --- | --- |
| **S0 — Kickoff** | Aug 31 – Sep 6 | Assign all owners (D8); lock session logistics (D1) & cohort size (D2); collaborators read the redesign doc; set weekly sync | Ops, all leads |
| **S1 — Kickoff (done/carried)** | Sep 7 – Sep 13 | Decisions locked (online, holidays, primer, ownership). *Carried into S2:* recruit TA + promo owner | Ops |
| **S2** | Sep 14 – Sep 20 | Rewrite **Weeks 1–2** decks + starter code; **draft the Python primer**; add the simple wait+`if`+fallback pattern; recruit TA/promo owner; decide D1b, D10 | Curriculum, Code, Ops |
| **S3** | Sep 21 – Sep 27 | Rewrite **Week 3** (feedback loop, the Problem #14 fix); draft **student setup guide**; test setup on 2–3 machine types; decide D5, D9 | Curriculum, Infra |
| **S4** | Sep 28 – Oct 4 | Rewrite **Weeks 4–5** (Coder, Benchmarker + safe-execution module); dataset delivery working end-to-end | Curriculum, Code, Infra |
| **S5** | Oct 5 – Oct 11 | Rewrite **Week 6** (Refiner/ablation) wired to the eval harness; draft the **200-pt rubric + variance-eval spec** | Curriculum, Assessment |
| **S6** | Oct 12 – Oct 18 | Rewrite **Week 7** (Assembling the Harness + light observability); finalize rubric; funder outreach in motion | Curriculum, Assessment, External |
| **S7** | Oct 19 – Oct 25 | Build **Week 8** ("Where This Goes Next" / flywheel) + prep the separate eval/presentation session materials; write optional appendices (Ollama reading, ADK no-GCP); recruitment push | Curriculum, Code, Ops |
| **S8 — Integration** | Oct 26 – Nov 1 | **Full pipeline dry-run from a clean clone** on a fresh machine; fix what breaks; close applications | Code, Infra, Ops |
| **S9 — Dry run** | Nov 2 – Nov 8 | **Teach-through / rehearsal** of Weeks 1–3 with a test student or collaborator; finalize student comms; confirm roster & access | All |
| **S10 — Launch** | Nov 9 – Nov 14 | Final polish, buffer for slippage, send welcome + setup instructions; **Cohort 1 begins Sat Nov 14** | All |

**Milestone gates (don't slip past these):**
- 🎯 **Sep 22:** TA and promotion owner recruited.
- 🎯 **Sep 27:** applications open (promo owner).
- 🎯 **Oct 18:** all 8 weeks of content + Python primer drafted.
- 🎯 **Nov 1:** clean-clone dry-run passes.
- 🎯 **Nov 8:** roster locked, students have setup instructions.
- 🚀 **Nov 14:** launch.

---

## 7. Master TODO checklist

Grouped by workstream. `[ ]` = open, `[~]` = in progress, `[x]` = done. Add owner initials in brackets as you claim items.

### Curriculum (NEW linear sequence — see Section 8)
- [ ] Build Week 1 deck — **Intro & the Map**: goal, vocabulary, full pipeline diagram, mental model *"the model samples, it doesn't know"*, verification/CP-is-verifiable (CS329A). (Teach sampler-not-oracle; skip LLM internals.)
- [ ] Build Week 2 deck — **Coder**: reliable call (wait+`if`-retry+Gemini→Groq) + structured output + generate. (Absorbs old W2 reliable-calls content.)
- [ ] Build Week 3 deck — **Benchmarker**: run safely, verdicts, the verifier. (From old W5.)
- [ ] Build Week 4 deck — **The Feedback Loop**: verdict→feedback→retry. (Old W3 content, moved here.)
- [ ] Build Week 5 deck — **Refiner I, Best-of-N**: sample several, keep the checked-best; *why* it works (ties to W1 sampler idea). (Split from old W6.)
- [ ] Build Week 6 deck — **Refiner II, Targeted/ablation**: fix one component at a time. (Split from old W6.)
- [ ] Build Week 7 deck — **Assemble the Harness** + light observability lesson.
- [ ] Build Week 8 deck — **Where This Goes Next** (self-improvement flywheel as concept; CS329A big ideas).
- [ ] Prepare separate eval/presentation session materials (held-out run, variance reporting, demo format)
- [ ] *Note:* most existing deck content is reusable — it mostly **moves** to a new week, not rewritten from scratch.
- [ ] Write optional appendix: local models (Ollama) reading
- [ ] Write optional appendix: ADK no-GCP path
- [ ] Add a one-slide MCP explainer + one pre-built MCP tool demo
- [x] **Pre-course Python readiness check** (`precourse/readiness_check.py` + `HANDOUT.md` + `INSTRUCTOR_GUIDE.md`) — hands-on, unit-tested, drafted & tested
- [x] Pre-course Python primer (`precourse/PYTHON_PRIMER.md`) — warm-up resource for students below READY
- [ ] Add instructor contact + submission channel to the handout; decide how students return results (email / form / LMS)

### Code
- [ ] Add the simple reliable-call pattern (wait + `if`-retry + Gemini→Groq fallback) — *trivial, low priority*
- [ ] Update `requirements.txt` off the single pinned provider
- [ ] Milestone 1 (Coder) starter code using structured output
- [ ] Milestone 2 (Benchmarker) harness + pragmatic sandbox (subprocess + resource limits, no network)
- [ ] Milestone 3 (Refiner) ablation scaffolding
- [ ] Milestone 4 (Integration) — compose + run report
- [ ] Lightweight tracing/log output students can read
- [ ] Reference/sample solution for instructors
- [ ] Variance-eval script (≥3 runs, reports spread + system config)

### Infra & setup
- [ ] Obtain/test Gemini AI Studio key path (confirm no GCP project needed)
- [ ] Obtain/test Groq fallback key path
- [ ] Write student setup guide (any laptop, free key, no cloud)
- [ ] Resolve dataset delivery (D5) and test it
- [ ] Test full setup on Mac, Windows, and a low-end machine
- [ ] (If D9 = yes) build the optional Colab notebook

### Assessment
- [ ] Adapt 200-pt rubric (Live presentation 100 / Repo + write-up 100) to the harness deliverable — assessed at the separate eval/presentation session
- [ ] Write the variance-eval spec students must report against
- [ ] Define the honesty / anti-overfitting grading criteria explicitly
- [ ] Update the sample README exemplar for the new eval story

### Ops & recruitment
- [ ] Recruit a **TA** and a **promotion owner** (Yu-Jen)
- [ ] Confirm online day/time + length (D1b)
- [ ] Decide cohort size (D2) and eval-session date (D10)
- [ ] Finalize application form + screening (promo owner)
- [ ] Choose recruitment channel + deadline (D6, promo owner)
- [ ] Publish delivery schedule (Section 8)
- [ ] Draft welcome + setup email (points students to the Python primer first)
- [ ] Set up weekly team sync

### External (funder + promo)
- [ ] Fill funding-ask placeholder (D7) in `promo/PROMO_funders.md`
- [ ] Hand promo text to whoever is doing graphics
- [ ] Funder/partner outreach
- [ ] Define the outcome metrics we'll report back to funders

---

## 8. Course delivery schedule (Cohort 1) — proposed, pending D3

**New linear sequence.** Assumes weekly Saturdays, **skipping Thanksgiving weekend (Nov 28) and the Dec 26 / Jan 2 holiday period.** Dates hold *if* the cohort runs on the Nov 14 peg (now theoretical — see status); the topics/order are the committed structure regardless of start date.

| Session | Date | Topic |
| --- | --- | --- |
| Week 1 | Sat **Nov 14** | Intro & the Map (vocab, pipeline diagram, "the model samples") |
| Week 2 | Sat **Nov 21** | Coder (reliable call + structured output) |
| — | *Nov 28* | *Skip — Thanksgiving weekend* |
| Week 3 | Sat **Dec 5** | Benchmarker (run safely, verdicts, the verifier) |
| Week 4 | Sat **Dec 12** | The Feedback Loop (verdict → feedback → retry) |
| Week 5 | Sat **Dec 19** | Refiner I — Best-of-N |
| — | *Dec 26 / Jan 2* | *Skip — holiday break* |
| Week 6 | Sat **Jan 9** | Refiner II — Targeted refinement (ablation) |
| Week 7 | Sat **Jan 16** | Assemble the Harness (+ observability) |
| Week 8 | Sat **Jan 23** | Where This Goes Next (self-improvement flywheel) |
| **Eval & Presentations** | **Sat Jan 30 (proposed) — date TBD (D10)** | Held-out run + variance reporting; student demos/presentations; rubric assessed |

*(If we don't skip holidays, everything shifts two Saturdays earlier. Holiday skips = D3; the eval-session date = D10.)*

---

## 9. Risks & mitigations

| Risk | Likelihood | Mitigation |
| --- | --- | --- |
| Model API timeouts recur (last cohort's pain) | Low | Simple wait + `if`-retry + Groq fallback; note quotas in setup guide |
| Non-CS students blocked by setup / Python | Medium-High | Pre-course Python primer (decided); setup guide tested on 3 machine types; keep everything framework-light |
| TA / promo owner not recruited in time | Medium | Recruit both by Sep 22 (gate); Yu-Jen covers ops in the interim |
| Single-owner bottleneck (Yu-Jen owns most tracks) | Medium-High | Front-load content; reuse existing assets aggressively; TA can take delivery load once recruited |
| Dataset (233 MB) trips up students | Medium | Resolve D5 with a pre-download step or subset; test before launch |
| Free-tier rate limits during live sessions | Medium | Fallback provider + backoff; stagger heavy calls; note quotas in setup guide |
| Recruitment underfills the cohort | Medium | **De-risked by the taster** — if the cohort doesn't fill, the 90-min taster is still the "something to show" for the drive. Full build continues in parallel. |
| New collaborators lack context | Low (this doc) | Section 1 onboarding + linked redesign doc |

---

## 10. Where things live

- **This plan:** `docs/INTERNAL_BUILD_PLAN.md`
- **Full redesign rationale + outline:** `docs/COURSE_REDESIGN_2026.md`
- **CS329A takeaways memo:** `docs/CS329A_TAKEAWAYS.md`
- **Near-term deliverable — taster workshop:** `taster/` (facilitator guide, demo notebook, slides outline, participant one-pager)
- **Current-state + file-by-file edit plan:** `docs/COURSE_AT_A_GLANCE.md`
- **Pre-course readiness check + primer:** `precourse/`
- **External copy:** `promo/`
- **Existing course assets:** `presentations/`, `problemSet/`, `finalProblemsets/`
- **Team sync notes / decisions log:** **[LINK?]**
