# Readiness Check — Instructor Guide

**Purpose.** A low-stakes, hands-on gate to see where each incoming (non-CS) student stands in Python *before* Week 1, so we can warm up the ones who need it and start the cohort on solid ground. It doubles as a gentle preview of the course's core loop (write code → run tests → read the verdict).

## How it works

Students fill in 9 small functions in `readiness_check.py` and run it. The built-in grader runs **13 checks** across the topics the course actually uses and prints a score, a per-topic PASS/FAIL breakdown, a readiness band, and a copy-pasteable **SUBMIT** block (also saved to `readiness_result.txt`). It's crash-safe — a broken or empty function is marked FAIL, it never halts the run.

## The bands and what to do ("go from there")

| Score | Band | What it means | Action |
| --- | --- | --- | --- |
| 11–13 | **READY** | Comfortable with the basics | Admit to Week 1, no action |
| 7–10 | **MOSTLY READY** | Solid, a couple of gaps | Admit; point them at the primer sections for their flagged topics |
| 4–6 | **NEEDS A WARM-UP** | Real gaps | Admit + assign the primer; invite to an optional warm-up/office hours |
| 0–3 | **LET'S GET YOU READY** | Not yet ready to keep pace | Reach out personally; primer + a warm-up session before they start |

These thresholds are a starting point — adjust to your cohort and capacity.

## Reading the results across the cohort

Each submission ends with two lines, e.g.:

```
 RESULT | Ada Lovelace | 6/13 | NEEDS A WARM-UP
 REVIEW | dictionaries, edge cases, logic
```

- **Scan the RESULT lines** to sort students into the four bands and size how much warm-up support you'll need.
- **Scan the REVIEW lines for patterns.** If most of the cohort fails the same topic (say, *dictionaries* or *edge cases*), that's a signal to add a short warm-up session or a targeted primer note for everyone — cheaper than helping each student one-on-one.
- The consistent `RESULT | name | score | band` format makes it easy to paste all submissions into a sheet and sort, if you want a tally.

## Honest limitations (worth knowing)

- **It's honor-system, not proctored.** Students can look things up (encouraged) or copy answers. That's fine — this is a *warm-up gate*, not the graded assessment. The real, harder-to-game evaluation is the course project itself (with its variance-based, honesty-rewarded rubric).
- **It measures Python readiness, not aptitude.** A low score means "needs warm-up," never "can't do this course." Frame it that way with students — the handout already does.
- **Keep the bar humane.** The goal is to *include* prepared learners, not to screen people out. When in doubt, admit + support.

## Files

- `readiness_check.py` — hand this to students (the tasks + grader).
- `HANDOUT.md` — student-facing instructions (add your contact info).
- `PYTHON_PRIMER.md` — the "just enough Python" warm-up to assign to anyone below READY.
- `readiness_result.txt` — what a student sends back (or they paste the SUBMIT block).
