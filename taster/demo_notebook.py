# ==============================================================
# TASTER DEMO — "Make an AI Fix Its Own Code"
# ==============================================================
# A 90-minute taster workshop demo. Designed to be run in Google
# Colab (colab.research.google.com), top to bottom, by the
# facilitator while participants watch.
#
# HOW TO USE IN COLAB:
#   - Each "# %%" marks a cell. In Colab, paste each block into its
#     own cell (or upload this file and use "File > ... > run").
#   - Run cells in order, live, during the session.
#   - Run the WHOLE thing once before the session to make sure it
#     works with your key. See the facilitator guide.
#
# WHAT IT SHOWS:
#   1. Ask an AI to write a program.
#   2. Run that program against HIDDEN tests.
#   3. It fails a tricky case.
#   4. Feed the failure back -> it fixes itself. (The whole idea.)
# ==============================================================


# %% [CELL 1] Setup — install the AI client (run once)
# In Colab this takes ~20 seconds.
!pip -q install google-generativeai groq


# %% [CELL 2] Your free API key
# Get a free key at aistudio.google.com  ("Get API key" — no billing,
# no cloud project). Paste it between the quotes.
# GROQ_KEY is an optional backup; get one free at console.groq.com.
import google.generativeai as genai

GEMINI_KEY = "PASTE_YOUR_FREE_GEMINI_KEY_HERE"
GROQ_KEY   = ""          # optional backup, can leave blank

MODEL = "gemini-2.0-flash"   # small, fast, free-tier friendly
genai.configure(api_key=GEMINI_KEY)
_llm = genai.GenerativeModel(MODEL)
print("Ready. Model:", MODEL)


# %% [CELL 3] Ask-the-AI helper (with the course's simple reliability habit)
# This is the whole "reliable call" idea the course teaches, in a few
# lines: make the call; if it fails, wait and try again; if it still
# fails, fall back to the backup provider. No framework needed.
import time, re

def ask_ai(prompt, tries=3):
    for attempt in range(tries):
        try:
            text = _llm.generate_content(prompt).text
            if text and text.strip():
                return text
        except Exception as e:
            print(f"   (hiccup: {e} — retrying in 3s)")
            time.sleep(3)
    # Fallback to Groq if Gemini keeps failing and a key is set.
    if GROQ_KEY:
        from groq import Groq
        out = Groq(api_key=GROQ_KEY).chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
        )
        return out.choices[0].message.content
    return ""

def extract_code(raw):
    """Pull the python out of the AI's reply."""
    m = re.search(r"```python\s*(.*?)```", raw, re.DOTALL)
    return (m.group(1) if m else raw).strip()

print("Helpers ready.")


# %% [CELL 4] The problem + HIDDEN tests
# A problem anyone can understand. The tricky part: ignore spaces,
# punctuation, and capitalization. Naive solutions miss that.
#
# Flip USE_TRICKY_VARIANT to True if the model keeps passing on the
# first try and you want to guarantee a failure to demo the fix.
USE_TRICKY_VARIANT = False

PROBLEM = """Write a Python function `is_palindrome(s)` that returns True if
the string is a palindrome, and False otherwise.
Ignore spaces, punctuation, and capitalization.
Return only a ```python code block with the function."""

if USE_TRICKY_VARIANT:
    # A slightly meaner ask that tempts an oversimplified answer.
    PROBLEM += "\nDo NOT use any imported libraries."

# (input, expected answer) — the AI never sees these.
HIDDEN_TESTS = [
    ("racecar", True),
    ("hello", False),
    ("", True),
    ("A man, a plan, a canal: Panama", True),   # ← the tricky one
    ("No 'x' in Nixon", True),                   # ← punctuation + caps
    ("Was it a car or a cat I saw?", True),
]

def check(fn):
    """Run the AI's function against the hidden tests. Returns (passed, total, first_failure)."""
    passed, first_fail = 0, None
    for text_in, expected in HIDDEN_TESTS:
        try:
            got = fn(text_in)
        except Exception as e:
            got = f"CRASH: {e}"
        if got == expected:
            passed += 1
        elif first_fail is None:
            first_fail = (text_in, expected, got)
    return passed, len(HIDDEN_TESTS), first_fail

print("Problem loaded. Hidden tests:", len(HIDDEN_TESTS))


# %% [CELL 5] Attempt #1 — the naive try (watch it stumble)
def run_ai_code(code):
    """Turn the AI's code text into a callable function we can test."""
    scope = {}
    exec(code, scope)
    return scope["is_palindrome"]

print(" Asking the AI to solve it...\n")
reply = ask_ai(PROBLEM)
code_v1 = extract_code(reply)
print(code_v1)

fn = run_ai_code(code_v1)
passed, total, fail = check(fn)
print(f"\n RESULT: passed {passed}/{total} hidden tests.")
if fail:
    text_in, expected, got = fail
    print(f" FAILED on: {text_in!r}")
    print(f"   expected {expected}, but the AI's code returned {got!r}")
else:
    print(" It passed everything on the first try! "
          "Set USE_TRICKY_VARIANT=True (Cell 4) and re-run to show a failure.")


# %% [CELL 6] Attempt #2 — feed the failure back (watch it fix itself)
# THIS is the whole idea of the course: the AI reads its own mistake
# and tries again. This little loop is a "harness."
if fail:
    text_in, expected, got = fail
    fix_prompt = f"""{PROBLEM}

Your previous solution was WRONG. It failed this case:
  input: {text_in!r}
  expected: {expected}
  your code returned: {got!r}
Fix the bug and return the corrected function in a ```python block."""

    print(" Telling the AI what went wrong and asking it to fix it...\n")
    reply2 = ask_ai(fix_prompt)
    code_v2 = extract_code(reply2)
    print(code_v2)

    fn2 = run_ai_code(code_v2)
    passed2, total2, fail2 = check(fn2)
    print(f"\n RESULT AFTER FIX: passed {passed2}/{total2} hidden tests.")
    print(" 🎉 The AI fixed its own code." if passed2 == total2
          else " Still not perfect — in the real course, the loop keeps going.")
else:
    print("Nothing to fix — it passed the first time. Try the tricky variant.")


# %% [CELL 7] YOUR TURN (optional, if participants follow along)
# Change the problem to anything you like and re-run cells 5 & 6.
# Ideas: "count the vowels in a string", "return the second-largest
# number in a list", "check if two words are anagrams".
#
# PROBLEM = "Write a Python function `count_vowels(s)` that ... "
# ... then re-run Cell 5 and Cell 6.
print("Try changing PROBLEM above and re-running cells 5 and 6!")
