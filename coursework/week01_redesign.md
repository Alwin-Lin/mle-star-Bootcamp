# Week 1 Redesign — From Scripts to Systems

**Source deck:** `presentations/week01_FromScriptsToSystems.pdf` (17 slides, by Alwin Lin)
**Status:** redesign spec for review — the actual deck rebuild is the later "software/handouts" phase.
**Goal of Week 1:** hook a non-CS audience, install the mental model (*you build a harness; the system beats the model*), get everyone set up, and make them believe they can do this. No milestone code yet.

---

## 1. What's in the current deck (audit)

| # | Current slide | Keep / Change / Cut |
| --- | --- | --- |
| 1 | Title: "From Scripts to Systems" · objectives = script vs system, Orchestrator + Sub-Agent architecture, build the agentic loop skeleton · "Week 1 of 4" | **Change** — retitle framing to harness; fix "of 4" → "of 8"; drop sub-agent emphasis |
| 2 | Agenda (at a glance, syllabus, what is MLE-STAR, API setup, Q&A) | **Change** — reorder around the new hook |
| 3 | Course at a glance + weekly schedule (04/19–06/07, GMT+8/-8, office hours) | **Change** — dates TBD (start is theoretical); update Week 7/8 names + separate eval session |
| 4 | Grading rubric — 100 pts: Architecture 20 / Loop 30 / Correctness 20 / Robustness 15 / Presentation 15 | **Decision needed** — reconcile with README's 200-pt (presentation 100 + repo 100). See Open Questions |
| 5–6 | "Welcome to MLE-Star" (title/visual) | **Keep** (1 slide) — merge the duplicate |
| 7–9 | MLE-Star: what is it / what it does / significance / why now | **Change** — reframe as the harness idea + why-now, less paper-centric |
| 10 | "Cool, but at what cost" | **Keep/Change** — good instinct; repoint at free-tier reality |
| 11–12 | Core concept / TLDR | **Change** — make the TLDR the three-piece loop (Coder→Checker→Refiner) |
| 13 | "Why Many Agents When One Good?" — subagents & loops | **Cut/defer** — conflicts with single-agent-first; move a light version to Week 7 |
| 14 | "Some Very Bad News" — Gemini free tier cut 50–80% | **Change** — becomes the setup for the reliability habit |
| 15 | "Somewhat Good News" — Gemma 4 rate limits | **Change** — replace Gemma workaround with Gemini AI Studio + Groq fallback |
| 16 | "What does it look like?" — Director/Manager/Researcher 3-agent design | **Cut/defer** — multi-agent; replace with the single try→check→fix loop |
| 17 | Q&A | **Keep** |

**Net:** the bones are usable, but the deck currently teaches *multi-agent orchestration* as the Week 1 mental model. We're swapping that for *one reliable agent (a harness)* and adding a real non-CS hook.

---

## 2. What changes and why

1. **Multi-agent → single harness.** Slides 13 & 16 make Director/Manager/Researcher the picture of "an AI system." Per our locked decision, Week 1 teaches one agent that loops (try → check → fix); multi-agent is a Week 7 aside. This is the biggest change and it makes Week 1 *simpler*, which suits the audience.
2. **Add the hook + thesis.** Open with prompt-vs-build, the word **harness** in plain language, and the **2% → 12%** stat (same model, better harness). This is currently missing and it's the emotional core.
3. **Add the verification lens (CS329A, lightly).** One slide: *how do we know the AI is right? we test it — and that's what makes self-improvement possible.* Competitive programming is a verifiable domain, which is *why* we teach with it.
4. **Positioning.** One line: "the accessible version of Stanford's CS329A — no PhD required."
5. **Provider story update.** Keep the honest "free tiers got worse" beat, but land on **Gemini AI Studio key (no cloud setup) + Groq fallback + the simple reliable-call habit** (wait → if it failed, retry → switch provider), not the Gemma-4 workaround. Reframe the rate-limit pain as *exactly why we teach the reliability habit.*
6. **Non-CS reassurance throughout.** Explicit "you don't need a CS background"; the pre-work Python primer is TA-owned (mention it exists).
7. **Housekeeping.** Fix "Week 1 of 4" → "of 8"; dates → TBD; reconcile the rubric.

---

## 3. Proposed new Week 1 outline (slide-by-slide)

Target ~14 slides, ~60 min + setup. Talking points included so it can be built or delivered directly.

1. **Title — From Scripts to Systems.** "Week 1 of 8." Subtitle: *You're going to build an AI that solves problems on its own.* Reassure: no CS background needed.
2. **Agenda.** The hook → the big idea → what we'll build → get set up → Q&A.
3. **Hook: everyone can prompt, almost no one can build.** Using an AI vs. building with one. "By Week 8 you'll have built one."
4. **The thesis: the model isn't the hard part.** The system around it — the **harness** — is. Define harness in plain words.
5. **Proof: 2% → 12%.** The *same* AI, two different harnesses. The scaffolding is the skill. (This justifies the whole course.)
6. **How do we know an answer is right? We test it.** Verification. And verification is what lets an AI *improve itself* — it can tell when it's wrong. Code is perfect for this (you can run it). That's why we teach with coding problems.
7. **Positioning.** "This is the accessible version of Stanford's CS329A (Self-Improving AI Agents) — same big ideas, no PhD, no cost."
8. **What you'll build: the loop.** try → **check** → fix → repeat. One diagram. Name the three jobs: **Coder** (writes) → **Checker/verifier** (tests) → **Refiner** (fixes). That's your harness.
9. **The 8-week map.** How the pieces get built: reliable model access (Wk2) → feedback loop (Wk3) → Coder (Wk4) → Benchmarker (Wk5) → Refiner (Wk6) → Assemble the harness (Wk7) → Where this goes next (Wk8) + a separate eval/demo session. Dates: TBD.
10. **The honest part.** It won't always succeed — and measuring that *honestly* is part of the craft (foreshadow the eval/repo deliverable). We reward truth over inflated numbers.
11. **Reality check: free AI isn't unlimited.** Free tiers tightened (the old "bad news"). We handle it, not fear it.
12. **Our setup: no cloud, any laptop.** Default = **Gemini AI Studio key** (plain key, no billing/console). Backup = **Groq**. The one habit that beats rate limits: *make the call; if it fails, wait and retry; if it still fails, switch provider.* (Preview of Week 2.)
13. **Logistics & expectations.** Schedule (TBD, online), grading overview, the Python primer exists (TA will point you to it), how to get help. "You can do this."
14. **Q&A.**

**Deferred out of Week 1:** Director/Manager/Researcher multi-agent design (→ a light Week 7 aside), deep MLE-STAR paper detail (→ woven through as method, not a lecture).

---

## 4. Open questions before the deck is rebuilt

1. **Rubric (blocking):** which is canonical — the deck's **100-pt / 5-category** rubric, or the README's **200-pt** (presentation 100 + repo 100)? They need to agree. Recommendation: keep the 200-pt split (it's the one tied to the honest-eval story) and express the deck's five categories as sub-points within the repo/presentation halves.
2. **Schedule slide:** leave dates as "TBD / announced before start," given the start date is currently theoretical? (Recommended, so the deck doesn't go stale.)
3. **Author/branding:** keep "by Alwin Lin" byline and current template, or restyle? (Cosmetic; promotion owner may have a view.)
4. **Live setup in Week 1?** Do we walk everyone through getting a Gemini key *in* the session (adds ~10 min, risks stragglers), or make it pre-work the TA handles? Recommendation: pre-work + a 2-min recap.

---

## 5. What I can do next

- Turn this outline into the actual **rebuilt Week 1 deck** (when we're in the software/handouts phase).
- Write **full speaker notes** for each slide.
- Move on to **Week 2** (the biggest content change: structured output + the reliable call).

*Nothing in the repo deck has been modified — this is a spec.*
