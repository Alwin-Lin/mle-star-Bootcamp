# Just Enough Python — Pre-Course Primer

**Do this before Week 1.** ~2–3 hours, self-paced. No prior coding needed.

You are **not** here to become a Python expert. You're here to learn the small slice of Python this bootcamp actually uses, so that in Week 1 you can focus on building your AI agent — not on syntax. If you can work through this primer and do the mini-project at the end, you're ready.

> **How to use this:** don't just read — *type and run every snippet yourself*. Programming is a hands-on skill; reading about it is like watching someone lift weights.

---

## 0. Getting Python running (pick one)

You need somewhere to run Python. Easiest options, in order:

1. **Google Colab (recommended if you're unsure) —** go to [colab.research.google.com](https://colab.research.google.com), click *New notebook*, type code in a cell, press ▶ (or Shift+Enter). Nothing to install. Works on any laptop, even a Chromebook.
2. **Your own computer —** install Python from [python.org/downloads](https://www.python.org/downloads/) (get version 3.11 or newer). Then run code by saving it in a file like `hello.py` and typing `python hello.py` in a terminal.

**Checkpoint:** run this and confirm you see the message.

```python
print("Python is working!")
```

---

## 1. Variables and the basic types

A **variable** is a name for a value. Python has a few basic types you'll use constantly:

```python
name = "Ada"          # str  — text, in quotes
count = 42            # int  — whole number
ratio = 0.75          # float — decimal number
passed = True         # bool — True or False

print(name, count, ratio, passed)
print(type(count))    # <class 'int'>
```

You don't declare types — Python figures them out. You can reassign freely: `count = count + 1`.

---

## 2. Strings (you'll use these a lot)

The bootcamp deals with problem statements and program output — all text. Learn these string moves:

```python
problem = "  Sum two numbers  "

print(problem.strip())          # "Sum two numbers" — removes surrounding spaces
print(problem.lower())          # lowercase
print(len(problem))             # length (number of characters)

# f-strings: insert values into text with {curly braces}
score = 18
total = 25
print(f"Solved {score} out of {total}")     # Solved 18 out of 25

# splitting text into a list of pieces
line = "3 5 7"
parts = line.split()            # ["3", "5", "7"]
print(parts)
```

**Why this matters:** an AI model returns text. You'll constantly clean it (`.strip()`), check it, and compare it to expected output.

---

## 3. Making decisions: `if` / `elif` / `else`

```python
verdict = "WA"

if verdict == "AC":
    print("Accepted! Stop.")
elif verdict == "TLE":
    print("Too slow — make it faster.")
else:
    print("Something else went wrong — try again.")
```

Note the **colon** and the **indentation** (4 spaces). Python uses indentation instead of braces to group code. This exact pattern — check the verdict, decide what to do — is the heart of the agent loop you'll build.

> This is also the whole "reliable model call" idea: *make the call, then `if` it failed, try again.* You already understand it.

---

## 4. Repeating things: loops

```python
# do something a fixed number of times
for attempt in range(5):            # 0, 1, 2, 3, 4
    print(f"Attempt {attempt}")

# do something for each item in a list
verdicts = ["WA", "WA", "AC"]
for v in verdicts:
    print(v)

# keep going until a condition changes
tries = 0
while tries < 3:
    print("trying...")
    tries = tries + 1
```

The agent's retry loop is a `for` or `while` loop with an `if` inside it. That's it.

---

## 5. Functions: naming a block of work

```python
def is_accepted(verdict):
    return verdict == "AC"

# use it
print(is_accepted("AC"))    # True
print(is_accepted("WA"))    # False

def greet(name, excited=False):
    if excited:
        return f"Hello, {name}!!!"
    return f"Hello, {name}."

print(greet("Sam"))
print(greet("Sam", excited=True))
```

A function takes **inputs** (arguments), does something, and usually `return`s a value. You'll write small functions like "generate a solution," "run the tests," "read the verdict."

---

## 6. Lists and dictionaries (holding data)

```python
# list: an ordered collection
scores = [12, 18, 25]
scores.append(20)          # add one
print(scores[0])           # first item -> 12
print(len(scores))         # 4

# dictionary: labeled values (key -> value)
problem = {
    "id": "two-sum",
    "difficulty": "easy",
    "time_limit": 2,
}
print(problem["difficulty"])   # easy
problem["solved"] = True       # add a new key
```

**Why this matters:** the programming problems you'll feed the AI arrive as **dictionaries** (an `id`, a `prompt`, some `tests`), and you'll collect results in **lists**.

---

## 7. Reading data: JSON

The course's problems are stored as **JSON** — which maps directly onto Python dictionaries and lists.

```python
import json

# a JSON string (e.g. loaded from a file)
raw = '{"id": "two-sum", "difficulty": "easy"}'
problem = json.loads(raw)      # turn JSON text into a Python dict
print(problem["id"])           # two-sum

# reading a JSON file
with open("problem.json") as f:
    problem = json.load(f)
```

You don't need to master files — just recognize that `json.loads` turns text into a dict you can use.

---

## 8. When things break: reading errors

Code breaks constantly — that's normal. The trick is **reading the error**. Python prints a *traceback*; the useful part is usually the **last line**.

```python
numbers = [1, 2, 3]
print(numbers[5])
```

gives:

```
IndexError: list index out of range
```

That tells you exactly what went wrong (you asked for item 5 in a 3-item list). A few you'll see often:

- `NameError` — you used a variable you never defined (or a typo).
- `TypeError` — you mixed incompatible types (e.g. added a number to text).
- `IndentationError` — your spacing is off.
- `KeyError` — you asked a dictionary for a key it doesn't have.

**Skill to practice:** when you hit an error, read the last line out loud and ask "what is it telling me?" You'll do this all course — including on the AI's code.

---

## 9. Installing and importing packages

Python comes with a lot built in (`json` above), and you can add more with `pip`.

```bash
pip install requests
```

```python
import json
from datetime import datetime

print(datetime.now())
```

In the bootcamp you'll install the package for the AI provider and `import` it the same way. You don't need to memorize this — just know the two steps: **install once, import to use.**

---

## 10. Talking to an AI model (a preview)

You'll get exact instructions in Week 2, but here's the shape so it's not new then. An API key is a password that identifies you to the service; you keep it in an **environment variable** rather than typing it in your code.

```python
import os

api_key = os.environ["GOOGLE_API_KEY"]   # read the key from the environment

# pseudocode for the pattern you'll build:
# response = model.generate("Write a program that adds two numbers")
# if response is empty or errored:
#     wait a moment and try again, or switch provider
# print(response)
```

Don't worry about the details now. Notice it's the same `if it failed, try again` idea from Section 3.

---

## Mini-project (do this to prove you're ready)

Write a small program that:

1. Stores this list of results: `["WA", "TLE", "WA", "AC"]`
2. Loops through them and prints a message for each verdict (use your `if`/`elif`/`else` from Section 3).
3. Counts how many were `"AC"` and prints `Solved X out of 4` using an f-string.
4. Wrap the counting in a function called `count_accepted(verdicts)` that returns the number.

<details>
<summary>Stuck? Peek at one solution</summary>

```python
def count_accepted(verdicts):
    count = 0
    for v in verdicts:
        if v == "AC":
            count = count + 1
    return count

results = ["WA", "TLE", "WA", "AC"]

for v in results:
    if v == "AC":
        print("Accepted!")
    elif v == "TLE":
        print("Too slow.")
    else:
        print("Try again.")

accepted = count_accepted(results)
print(f"Solved {accepted} out of {len(results)}")
```
</details>

If you can write (or fully follow) that, **you're ready for Week 1.**

---

## If you want a little more

Optional, only if you have time and want reinforcement — all free:

- [Python.org's official beginner tutorial](https://docs.python.org/3/tutorial/) (sections 3–5 cover everything above)
- [futurecoder.io](https://futurecoder.io) — interactive, in-browser, beginner-friendly

You do **not** need these to start. The primer above is enough.
