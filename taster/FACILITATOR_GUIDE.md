# Taster Workshop — Facilitator Guide

## "Make an AI Fix Its Own Code" · 90 minutes · online · no experience needed

**Audience:** prospective students (general, non-CS). **Goal:** give them one real "whoa" moment — watching an AI write code, fail a test, and fix itself — and leave them wanting the full course. **Bonus use:** record this session (or a dry run) as the show-piece for the Thanksgiving fundraising drive.

---

## What participants leave with

- A gut-level understanding of what an "AI agent" actually is: not a magic chatbot, but a **loop** — try, check, fix, repeat.
- The one idea the whole course is built on: *the model isn't the hard part; the system around it is.*
- Proof they can do this without a CS degree.
- A link to sign up for the full program.

## The one thing to get right

Everything builds to **one moment** (~minute 45): the AI's code fails a hidden test, the facilitator feeds the failure back, and the AI fixes itself. Protect the time for that. If you're running long, cut the discussion, not the demo.

---

## Before the session (facilitator setup — 15 min, do it once)

1. Open the demo notebook (`demo_notebook.py`) in **Google Colab** (File → Upload, or paste the cells). Colab needs no install and runs in the browser.
2. Get a **free Google AI Studio API key** (aistudio.google.com → "Get API key" — a plain key, no billing, no cloud project) and paste it into the key cell. Have a **Groq** free key ready as backup in case Gemini is slow.
3. **Run the whole notebook once, start to finish, before the session.** Confirm the naive attempt fails a case and the loop then fixes it. If the model happens to pass on the first try, flip `USE_TRICKY_VARIANT = True` (see the notebook) so a failure is reliable.
4. Have the notebook pre-opened and pre-run to Cell 3 when people arrive, so you're not typing setup live.
5. Prepare a shared "copy this notebook" link for anyone who wants to follow along (optional — most will just watch).

**Contingency:** if the API is down or slow mid-session, open `demo_notebook.py`'s `SAMPLE_RUN.txt` transcript (a captured successful run) and walk through that instead. The story works even from the transcript.

---

## Run of show (90 minutes)

| Time | Segment | What you do |
| --- | --- | --- |
| 0:00–0:10 | **Welcome & hook** | Warm welcome. One-line promise: *"In the next 90 minutes you'll watch an AI solve a problem it gets wrong the first time — and you'll be the one who makes it fix itself. No coding experience needed."* Quick poll: "Have you used ChatGPT or similar? Have you ever written code?" (Sets that most haven't — that's fine.) |
| 0:10–0:25 | **The big idea** | Slides 2–5. Prompting vs. *building*. The model is just one part. Introduce the word **harness** in plain language: "the system you build around the AI so it's actually reliable." Drop the stat: the *same* AI can go from solving 2% of problems to 12% depending on the harness around it. Ask: "If an AI writes an answer, how would you know if it's *right*?" Guide them to: **you test it.** That's the secret — in coding, we can check answers automatically. |
| 0:25–0:45 | **Live demo, part 1 — the naive try** | Share screen, run the notebook. Cell by cell: (a) here's a problem a human can understand — *is this a palindrome, ignoring punctuation and capitals?* (b) we ask the AI to write the code, (c) we run it against **hidden tests** it never saw. Watch it **pass the easy cases and fail the tricky one** (the one with punctuation). Narrate the verdict out loud: "It got 'racecar' right but failed 'A man, a plan, a canal: Panama'." Let that land — the AI was confidently wrong. |
| 0:45–1:05 | **Live demo, part 2 — make it fix itself** | The payoff. Show the failing case, then **feed the failure back to the AI** ("your code failed this input, here's what it should return") and re-run. Watch it pass. *This loop is the whole idea.* Now involve them: "What should we ask it to solve next?" Take a suggestion, run it live. If time and interest allow, share the copy-link so a few can try in their own Colab. |
| 1:05–1:20 | **What just happened** | Slides 6–8. Name the three pieces they just saw: the **Coder** (writes it), the **Checker** (tests it — the "verifier"), the **Refiner** (fixes it from the feedback). That's a harness. Connect to the real world: this is what "AI engineers" actually do, and it's a job you can grow into without a CS degree. One honest note: it doesn't always succeed — and *learning to measure that honestly* is part of the craft. |
| 1:20–1:30 | **The course & sign-up** | Slide 9–10. What the full program is (8 weeks, online, free tools, build your own agent). Who it's for (them!). The CTA: how to sign up / register interest. Open Q&A. End on the promise: "You just did in 90 minutes what most people think requires a computer science degree." |

---

## Talking points that land (steal these)

- "An AI on its own is like a brilliant intern who never checks their work. The *harness* is the checklist that makes them reliable."
- "We're not going to teach you to compete with the AI at writing code. We're going to teach you to *manage* one."
- "The magic isn't the answer. The magic is that it can tell it was wrong and try again."
- (Verification) "Self-improvement only works when you can check the work. Code is perfect for this — you can run it. That's why we teach with code."
- (Accessibility) "There's a famous Stanford course on this — for PhD students. This is the version for the rest of us."

## Facilitation tips

- **Keep energy on the loop, not the syntax.** Nobody needs to read the code line by line; they need to feel the try→check→fix rhythm.
- **Narrate the AI's mistakes warmly.** The failure is the fun part, not an embarrassment — it's the setup for the fix.
- **Invite predictions.** Before each run: "Think it'll pass or fail?" Gets everyone invested.
- **Don't apologize for it being simple.** Simple + real beats complex + hand-wavy for this audience.
- If a participant is clearly technical and racing ahead, point them at the full-course sign-up and the notebook to explore solo.

## Success = 
Most people say some version of "wait, *I* could do that?" and at least a few sign up. If you only get one thing across, get across the loop.
