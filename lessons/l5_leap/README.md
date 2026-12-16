# Lesson 5: Who checks the tests?

**The habit:** Check the answer somewhere else.

## What we asked the AI

> Write a function that says if a year is a leap year, and write tests for it.

It wrote [`code.py`](code.py) and told us:

> A leap year happens every 4 years. I wrote three tests and they all pass, so the function is correct.

## 1. Predict

Read the code. Don't run it yet. Write down what you think each line gives back.

| Code | My guess |
| --- | --- |
| `is_leap_year(2024)` | |
| `is_leap_year(2000)` | |
| `is_leap_year(1900)` | |

## 2. Run it

From the main folder, start Python with `python3` and try each line:

```python
from importlib import import_module
is_leap_year = import_module("lessons.l5_leap.code").is_leap_year
is_leap_year(2024)
```

Which guess was wrong? That's the interesting one.

## 3. Find the problem

Write one sentence: "It goes wrong when ___, because ___."

<details><summary>I'm stuck</summary>

Look up the full rule for leap years somewhere that isn't an AI. What's special about years that end in 00?

</details>

## 4. Fix it

Change `code.py`, then check your work:

```
python3 check.py 5
```

## 5. Talk about it

- All the tests passed and the code was still wrong. How?
- The same AI wrote the code and the tests. Why is that a problem?
- Add a test to `code.py` that fails on the AI's version. How did you know the right answer?
