# Week 1 — From Scripts to Systems · Slide Content

**Speaker-ready content for the Week 1 deck.** For each slide: the on-slide text (keep it big and sparse) and speaker notes (what the facilitator actually says/does). Audience: general, non-CS. Tone: warm, plain, no jargon without a plain-language gloss. ~90 min.

> Hand this to whoever builds the PPTX. On-slide text is deliberately minimal; the notes carry the teaching.

---

### Slide 1 — Title

**On slide:**
- From Scripts to Systems
- Week 1 · Building AI Agents
- CS Equity AI

**Notes:** Welcome people as they arrive. Open warm: "You're in the right place whether or not you've ever written a line of code." One-line promise for the whole course: *by the end, you'll have built an AI that solves problems on its own — and you'll understand exactly how it works.*

---

### Slide 2 — Today

**On slide:**
1. What we're building (and why it's a big deal)
2. How the course runs
3. Get your tools working
4. Q&A

**Notes:** Keep it to 20 seconds. Signal that the last third is hands-on setup, so nobody panics when we open a notebook.

---

### Slide 3 — The big idea ★

**On slide:**
- Everyone can *use* an AI. Almost no one can *build* with one.
- The model isn't the hard part. **The system around it is.**

**Notes:** This is the thesis of the whole course. Draw the distinction: typing into a chatbot = *using*. Building the machinery that makes an AI reliable enough to do real work = *building* — that's the skill worth having. Introduce the word **harness**, in plain language: *"the system you build around the AI to make it dependable."* Drop the fact that lands it: the **same** AI model can go from solving 2% of problems to 12% purely based on the harness around it — a 6× difference from the system, not the model. "We're not going to teach you to out-code the AI. We're going to teach you to *manage* one."

---

### Slide 4 — How do you know it's right? ★

**On slide:**
- If an AI writes an answer… how do you know it's correct?
- You **test** it.
- AI can only get better where it can **check its own work.**

**Notes:** Ask the room the question and let them answer. Land it: the reason AI can *improve itself* is that in some areas we can automatically check whether an answer is right — and **code is the perfect example** (you can just run it and see). That's why this course teaches with code: it's a place where the AI can genuinely tell it was wrong and try again. (One honest line, optional: "There's a well-known Stanford course on exactly this idea — for PhD students. This is the version built for the rest of us.")

---

### Slide 5 — What we're building: MLE-STAR

**On slide:**
- An AI agent that solves programming problems on its own
- Read the problem → write code → test it → fix itself → repeat
- Based on a real 2025 research method (MLE-STAR)

**Notes:** Keep this tight — trimmed from the old deck. Show the loop in one breath. Reassure: "You will build this, piece by piece, over eight weeks. Today is just the map." Name that it's grounded in real published research so it doesn't feel like a toy.

---

### Slide 6 — Many agents, or one good one? ★

**On slide:**
- A "sub-agent" = a specialized helper with one job
- Ours: the **Coder**, the **Checker**, the **Refiner**
- Rule of thumb: **one good agent beats five mediocre ones**
- (Bigger systems chain many — more on that in Week 7)

**Notes:** This replaces/sharpens the old "why many agents when one's good?" slide. Explain a sub-agent as a *role*, not a separate robot: the same AI, asked to do one specific job at a time — write the code, check the code, fix the code. That division of labor *is* how real "AI harnesses" are built. Then the honest lesson: adding more agents adds coordination and more ways to fail, so professionals start with one strong loop and only add agents when a task truly needs it. Preview: "Some real systems chain many specialists — a Director, a Manager, a Researcher — we'll look at when that's worth it in Week 7."

---

### Slide 7 — How the course runs

**On slide:**
- 8 weekly sessions, online, hands-on
- Week 1 The Agentic Loop · Week 2 Talking to the Model · Week 3 Context & Feedback · Week 4 Coder · Week 5 Benchmarker · Week 6 Refiner · Week 7 Assembling the Harness · Week 8 Where This Goes Next
- Plus a separate session for demos + evaluation

**Notes:** Walk the arc quickly — each week you add one piece, and by the end the pieces form your working agent. Note that we label sessions by week number (dates confirmed separately). Mention the separate wrap-up session where they present and we measure results honestly.

---

### Slide 8 — What "passing" looks like

**On slide:**
- Two deliverables:
  - A live walkthrough of your working agent (one success + one honest failure)
  - Your project repository (clear, reproducible, honest about results)
- Graded **pass/fail** — not chasing points

**Notes:** Keep it low-stress for a non-CS crowd: this is pass/fail, not a leaderboard. What we reward is *honesty* — a working demo and a truthful account of what worked and what didn't. Overstating your results or hiding failures is the only real way to do badly. "We'd rather see an agent that fails on 3 problems and an honest explanation than a suspiciously perfect score." Both deliverables are assessed at the separate demo/eval session.

---

### Slide 9 — The reality of free AI (and how we handle it) ★

**On slide:**
- Free AI access got tighter in 2026 (rate limits cut sharply)
- Our default: **Gemma 4 26B** (free, generous enough)
- When a call is slow or blocked: **wait → retry → switch to backup (Groq)**
- A few lines, not magic

**Notes:** Be honest that free tiers are limited and last time this caused hangs. Frame it as a lesson, not a warning: reliability is part of the harness. The whole fix is *make the call; if it doesn't come back, wait a moment and try again; if it still fails, use a backup provider.* That's it — and it's exactly the kind of thing we mean by "the system around the model." We'll build this properly in Week 2; today we just make sure everyone can make one successful call.

---

### Slide 10 — Let's get you set up

**On slide:**
- 1. Open the notebook (Google Colab — nothing to install)
- 2. Paste your free API key
- 3. Make one call to the AI and see it reply
- Stuck? That's what this time is for.

**Notes:** This is the make-or-break practical bit for a non-CS cohort — budget real time. Walk through getting a free AI Studio key (no billing, no cloud account) and running the first cell together. Goal by end of session: **everyone has made at least one successful AI call.** Have the TA watch chat for people who are stuck. If someone can't get a key working, pair them or give them a shared backup key so nobody leaves blocked.

---

### Slide 11 — Before next week

**On slide:**
- ✅ You made your first AI call today
- Next week: making the AI reliable, and reading its answers properly
- Questions?

**Notes:** Recap the one win (they talked to an AI in code). Tease Week 2 (structured answers + the reliability habit). Open Q&A. Close on the encouragement: "You just did the thing most people think needs a CS degree."

---

## Build notes for the deck-maker

- Keep on-slide text large and minimal; the notes above are the script, not slide copy.
- Slides marked ★ are the new/changed ones (3, 4, 6, 9); the rest are lightly updated from the existing deck.
- Reuse the existing deck's visual style; only the content changes.
- The live portion (slides 9–10) uses the same notebook approach as the taster (`taster/demo_notebook.py`) — a good source for the setup cells.
