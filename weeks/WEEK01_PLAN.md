# Week 1 — From Scripts to Systems (Update Plan)

**Status:** working plan for the Week 1 content update. Grounded in the current deck (`presentations/week01_FromScriptsToSystems.pdf`, 17 slides, by Alwin Lin).

---

## What Week 1 is for

The opening session. It has to do three jobs at once: orient students to the course, land the *one big idea* (you build a harness), and get everyone's API access working so Week 2 isn't a setup disaster. For a non-CS audience, Week 1 is where we win or lose them.

---

## Current deck at a glance (what's there now)

17 slides, structured as:

1. **Title + goal** — "Understand what makes an AI system different from a plain script, grasp the Orchestrator and Sub-Agent architecture, build the skeleton of the iterative agentic loop."
2. **Agenda** — Course at a glance · Syllabus · Welcome & End Goal (What is MLE-STAR) · Infrastructure & API Setup ("Wrappers") · Q&A.
3. **Course at a glance** — meeting times (Sun 08:00–09:00 GMT+8 / Sat 17:00–18:00 GMT-8); 8-week schedule dated **04/19 → 06/07** (last cohort's spring dates).
4. **Grading rubric** — **100 pts**: System Architecture & Components (20), The Autonomous Loop (30), Task Correctness & Benchmarking (20), Robustness & API Safety (15), Presentation & Code Clarity (15).
5. **Welcome to MLE-STAR** — what is it / what it does / significance / "why all of a sudden" / "cool, but at what cost."
6. **Core concept** — *"Why Many Agents When One's Good?"* — subagents and loops: why they exist, use cases.
7. **"Some very bad news"** — Gemini free tier cut 50–80% in early 2026 (lists Gemini 3.1 Flash Lite, 2.5 Flash Lite, 3 Flash).
8. **"Somewhat good news"** — Gemma 4 (released Apr 2, 2026): Gemma 4 26B & 31B, 15 RPM, unlimited TPM, 1.5K RPD.
9. **"What does it look like"** — the second project as three agents: Director / Manager / Researcher.
10. **Q&A.**

**What's already good here:** the deck is honest and current about the rate-limit reality, it already frames the system as orchestrator + sub-agents, and it already raises the right question ("why many agents when one's good?"). We build on this, we don't replace it.

---

## What changes in Week 1 (and what stays)

**Keep (works, on-message):**
- The orchestrator + sub-agent framing and the "why many agents when one's good?" slide — this is the correct 2026 instinct (see the sub-agents section below).
- The rate-limit reality slides (they explain last cohort's timeouts) and the Gemma 4 pivot.
- The setup/API portion — critical for a non-CS cohort.

**Add / reframe:**
1. **Lead with the harness thesis, in plain language.** Before "what is MLE-STAR," add one slide: *the model isn't the hard part — the system around it is.* Introduce **harness** = "the system you build around the AI to make it reliable." Use the 2%→12% stat.
2. **Add the verification idea (CS329A).** One slide: *how do you know the AI is right? You test it.* Self-improvement only works where you can check the work — code is the perfect domain, which is why we teach with it. This is the intellectual "why" for the whole course and the CP domain.
3. **Sharpen the sub-agent framing** (see next section) — a "sub-agent" = a specialized *role/call* (Coder, Checker, Refiner), and the honest "one good agent beats five mediocre ones" lesson. Preview multi-agent patterns as a Week 7 topic.
4. **Position it** — one line: this is the accessible, non-postgrad version of the ideas in Stanford CS329A.
5. **Turn the reliability slide into a lesson**, not just bad news: the fix is a simple *wait → if it failed, retry → fall back to Groq*. A few lines, not a framework. (Previews Week 2.)

**Fix (cross-cutting, surfaced below):** the rubric point-total mismatch, the stale dates, and the model default.

---

## The sub-agents question (decision)

**Question raised:** do we need to deal with sub-agents / multi-agent, given it deviates from the course but is closer to what modern harnesses do?

**Decision: keep sub-agents as *framing*, don't build a multi-agent system.**

- Modern, honest consensus (and CS329A's line): **a strong single-agent harness first; add agents only when a task truly needs it.** Every extra agent adds coordination cost and failure surface. The deck's existing "why many agents when one's good?" slide is already right.
- In this course, a **"sub-agent" = a specialized role the orchestrator calls** — the Coder, the Checker/Benchmarker, the Refiner. That's accurate to how real harnesses are built ("hand-constructed graphs" of roles) and it's already what the course does. We keep the word and make this precise.
- We do **not** have students build agent-to-agent orchestration (separate autonomous agents messaging each other). For a non-CS, 8-week course that would be scope creep with little payoff.
- The deeper **multi-agent patterns** (planner/worker, the Director/Manager/Researcher example) are **previewed in Week 1** and **discussed as a concept in Week 7** — with the honest caveat that harness quality beats agent count. This is where the earlier redesign already parked multi-agent.

Net effect: this brings the course *closer* to modern practice (single-agent-first is the current best practice), while keeping the linear loop spine intact. No deviation required.

---

## Proposed new Week 1 outline (slide-by-slide)

Target ~90 min. New/changed slides marked ★.

1. **Title** — From Scripts to Systems.
2. **Agenda.**
3. ★ **The promise / harness thesis** — the model isn't the hard part; the system around it (the *harness*) is. 2%→12% stat.
4. ★ **How do you know it's right? → verification** — you test it; code is checkable; that's why we learn with code (CS329A framing, plain language).
5. **Welcome to MLE-STAR** — what it is / does / why it matters (kept, trimmed).
6. **Sub-agents & loops, sharpened** — a sub-agent = a specialized role (Coder/Checker/Refiner); *why many agents when one's good?* → one good agent first; more only when needed. Preview: bigger systems (Director/Manager/Researcher) — "more on this in Week 7."
7. **Course at a glance** — 8-week schedule labeled by week (no calendar dates).
8. **Grading** — 200-point structure (presentation 100 / repo 100), graded pass/fail; note eval + presentations happen at the separate session.
9. **The rate-limit reality → the fix** — free-tier was cut 50–80%; default to Gemma 4 26B; the reliability habit is wait→retry→Groq fallback (preview Week 2).
10. **Infrastructure & API setup** — get your free AI Studio key working, live. (The make-or-break practical bit.)
11. **Q&A / what to do before Week 2.**

---

## Cross-cutting fixes — RESOLVED (Sep 23)

1. **Rubric.** ✅ Use the **200-point structure** (Live presentation 100 / Repo 100), but graded **simple pass/fail** — not fine-grained points. The 200 gives structure; the bar is just pass/fail. Drop the deck's old 100-pt breakdown.
2. **Dates.** ✅ Label classes by **"Week 1, Week 2…" (relative)** — no calendar dates — given the flexible start. Simplest and won't go stale.
3. **Model default.** ✅ **Gemma 4 26B** (via the AI Studio key), Groq fallback. Update the taster notebook's model ID to match.
4. **Meeting time.** Still open — confirm the online day/time for the cohort (build-plan D1b) when the start firms up. Not a blocker for content.

---

*Fits into: `docs/COURSE_AT_A_GLANCE.md` (whole-course map), `docs/COURSE_REDESIGN_2026.md` (rationale). Multi-agent lands in Week 7 per those docs.*
