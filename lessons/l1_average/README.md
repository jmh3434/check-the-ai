# Lesson 1: It runs, but is it right?

**The habit:** Try a second example. One that works doesn't prove much.

## What we asked the AI

> Write a function that gives the average of a list of quiz scores.

It wrote [`code.py`](code.py) and told us:

> This function adds up the scores and divides by how many there are. It works for any list of scores!

## 1. Predict

Read the code. Don't run it yet. Write down what you think each line gives back.

| Code | My guess |
| --- | --- |
| `average([80, 90, 100])` | |
| `average([80, 85])` | |
| `average([])` | |

## 2. Run it

From the main folder, start Python with `python3` and try each line:

```python
from importlib import import_module
average = import_module("lessons.l1_average.code").average
average([80, 90, 100])
```

Which guess was wrong? That's the interesting one.

## 3. Find the problem

Write one sentence: "It goes wrong when ___, because ___."

<details><summary>I'm stuck</summary>

Look closely at the division. What's the difference between `/` and `//`? Then ask what happens when the list is empty. For this lesson, an average of no scores should be `None`.

</details>

## 4. Fix it

Change `code.py`, then check your work:

```
python3 check.py 1
```

## 5. Talk about it

- The first example worked. Why wasn't that enough?
- The AI said it works for "any list". Was that true?
- We chose `None` for an empty list. What else could you choose, and who should decide?
