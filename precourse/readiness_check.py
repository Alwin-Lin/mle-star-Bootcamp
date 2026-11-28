"""
============================================================
 CS Equity AI  ·  Build an AI Agent Harness (Bootcamp)
 PYTHON READINESS CHECK        (about 30-45 minutes)
============================================================

 This is NOT a test you can fail. It tells you (and us) whether
 you're ready to start, or whether a little warm-up would help.
 It's also your first taste of the whole course: you write code,
 you run tests, you read the results.

 WHAT TO DO
 ----------
   1. Put your name in STUDENT_NAME below.
   2. Fill in each function where it says  # YOUR CODE HERE
      (delete the line that says `pass` and write your answer).
   3. Run this file:
        - In Google Colab: press the ▶ button.
        - On your laptop:   python readiness_check.py
   4. Read your readiness report at the bottom of the output.
   5. Send us the "SUBMIT THIS" block it prints (or the file
      readiness_result.txt it saves next to this one).

 You may look things up. You may use the primer. There is no
 time limit. Do as much as you can.
============================================================
"""

STUDENT_NAME = ""   # <-- put your name between the quotes, e.g. "Ada Lovelace"


# ============================================================
#  YOUR TASKS  —  fill each one in.
# ============================================================

def greet(name):
    """Return a greeting.
    Example:  greet("Ada")  ->  "Hello, Ada!"
    """
    # YOUR CODE HERE
    pass


def clean(text):
    """Remove spaces from the start/end of text and make it UPPERCASE.
    Example:  clean("  wa ")  ->  "WA"
    """
    # YOUR CODE HERE
    pass


def verdict_message(verdict):
    """Return a message for a verdict.
      "AC"  -> "Accepted"
      "TLE" -> "Too slow"
      anything else -> "Try again"
    Example:  verdict_message("TLE")  ->  "Too slow"
    """
    # YOUR CODE HERE
    pass


def count_accepted(verdicts):
    """Given a list of verdicts, return how many are "AC".
    Example:  count_accepted(["AC", "WA", "AC"])  ->  2
    """
    # YOUR CODE HERE
    pass


def average(numbers):
    """Return the average of a list of numbers.
    If the list is empty, return 0.0 (don't crash!).
    Example:  average([2, 4, 6])  ->  4.0
              average([])         ->  0.0
    """
    # YOUR CODE HERE
    pass


def parse_ints(line):
    """Turn a line of space-separated numbers into a list of ints.
    Example:  parse_ints("3 5 7")  ->  [3, 5, 7]
    """
    # YOUR CODE HERE
    pass


def get_field(problem, key):
    """Return problem[key] if it exists, otherwise return "missing".
    Example:  get_field({"id": "two-sum"}, "id")          ->  "two-sum"
              get_field({"id": "two-sum"}, "difficulty")  ->  "missing"
    """
    # YOUR CODE HERE
    pass


def first_failing(results):
    """Return the INDEX of the first verdict that is not "AC".
    If they are all "AC", return -1.
    Example:  first_failing(["AC", "AC", "WA"])  ->  2
              first_failing(["AC", "AC"])        ->  -1
    """
    # YOUR CODE HERE
    pass


def tally(verdicts):
    """Count how many times each verdict appears, as a dictionary.
    Example:  tally(["AC", "WA", "AC"])  ->  {"AC": 2, "WA": 1}
    (This one is a little harder — it's okay to skip it.)
    """
    # YOUR CODE HERE
    pass


# ============================================================
#  DO NOT EDIT BELOW THIS LINE
#  (this is the grader — it runs your functions against tests)
# ============================================================

def _check(topic, desc, got, expected):
    ok = got == expected
    hint = "" if ok else f"got {got!r}, expected {expected!r}"
    return (ok, topic, desc, hint)


def _tests():
    return [
        _check("strings", 'greet("Ada")', _safe(greet, "Ada"), "Hello, Ada!"),
        _check("strings", 'clean("  wa ")', _safe(clean, "  wa "), "WA"),
        _check("if / else", 'verdict_message("TLE")', _safe(verdict_message, "TLE"), "Too slow"),
        _check("if / else", 'verdict_message("AC")', _safe(verdict_message, "AC"), "Accepted"),
        _check("loops + lists", 'count_accepted(["AC","WA","AC"])', _safe(count_accepted, ["AC", "WA", "AC"]), 2),
        _check("edge cases", "average([]) (empty list)", _safe(average, []), 0.0),
        _check("loops + math", "average([2,4,6])", _safe(average, [2, 4, 6]), 4.0),
        _check("strings -> list", 'parse_ints("3 5 7")', _safe(parse_ints, "3 5 7"), [3, 5, 7]),
        _check("dictionaries", 'get_field({"id":"x"}, "id")', _safe(get_field, {"id": "x"}, "id"), "x"),
        _check("dictionaries", 'get_field({"id":"x"}, "nope")', _safe(get_field, {"id": "x"}, "nope"), "missing"),
        _check("logic", 'first_failing(["AC","AC","WA"])', _safe(first_failing, ["AC", "AC", "WA"]), 2),
        _check("logic", 'first_failing(["AC","AC"])', _safe(first_failing, ["AC", "AC"]), -1),
        _check("dictionaries (harder)", 'tally(["AC","WA","AC"])', _safe(tally, ["AC", "WA", "AC"]), {"AC": 2, "WA": 1}),
    ]


def _safe(fn, *args):
    """Run a student function without letting a crash stop the whole check."""
    try:
        return fn(*args)
    except Exception as e:  # noqa: BLE001
        return f"<error: {type(e).__name__}>"


def _run():
    results = _tests()
    passed = [r for r in results if r[0]]
    failed = [r for r in results if not r[0]]
    total = len(results)
    score = len(passed)

    lines = []
    lines.append("=" * 60)
    lines.append(" PYTHON READINESS CHECK — RESULTS")
    lines.append("=" * 60)
    name = STUDENT_NAME.strip() or "(no name entered!)"
    lines.append(f" Name: {name}")
    lines.append("")
    for ok, topic, desc, hint in results:
        mark = "PASS" if ok else "FAIL"
        line = f"  [{mark}]  {topic:<22}  {desc}"
        if not ok and hint:
            line += f"\n           -> {hint}"
        lines.append(line)
    lines.append("")
    lines.append(f" SCORE: {score} / {total} checks passed")
    lines.append("")

    # readiness band
    if score >= 11:
        band = "READY"
        advice = "You're set. See you in Week 1!"
    elif score >= 7:
        band = "MOSTLY READY"
        advice = ("You're in good shape. Before Week 1, skim the primer "
                  "sections for the topics you missed above.")
    elif score >= 4:
        band = "NEEDS A WARM-UP"
        advice = ("Please work through the primer before Week 1, focusing on "
                  "the failed topics. Come to office hours if you'd like help.")
    else:
        band = "LET'S GET YOU READY"
        advice = ("No worries — this just means we should get you some support "
                  "first. Please contact us so we can help you warm up before the course.")

    # which topics need work
    weak = sorted({r[1] for r in failed})

    lines.append(f" READINESS: {band}")
    lines.append(f" {advice}")
    if weak:
        lines.append(f" Topics to review: {', '.join(weak)}")
    lines.append("")
    lines.append("-" * 60)
    lines.append(" SUBMIT THIS TO YOUR INSTRUCTOR (copy everything between the lines)")
    lines.append("-" * 60)
    lines.append(f" RESULT | {name} | {score}/{total} | {band}")
    if weak:
        lines.append(f" REVIEW | {', '.join(weak)}")
    lines.append("-" * 60)

    report = "\n".join(lines)
    print(report)

    # also save to a file so students can just send us the file
    try:
        with open("readiness_result.txt", "w", encoding="utf-8") as f:
            f.write(report + "\n")
        print("\n(Saved a copy to readiness_result.txt — you can send us that file.)")
    except Exception:  # noqa: BLE001
        print("\n(Could not save a file here — just copy the SUBMIT block above.)")


if __name__ == "__main__":
    _run()
