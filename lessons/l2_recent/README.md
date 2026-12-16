# Lesson 2: Check the edges

**The habit:** Try zero, one and too many.

## What we asked the AI

> Write a function that returns the last n scores from a list.

It wrote [`code.py`](code.py) and told us:

> Python slicing makes this easy. A negative index counts from the end of the list, so this returns the last n items.

## 1. Predict

Read the code. Don't run it yet. Write down what you think each line gives back.

| Code | My guess |
| --- | --- |
| `recent([5, 6, 7, 8], 2)` | |
| `recent([5, 6, 7, 8], 10)` | |
| `recent([5, 6, 7, 8], 0)` | |

## 2. Run it

From the main folder, start Python with `python3` and try each line:

```python
from importlib import import_module
recent = import_module("lessons.l2_recent.code").recent
recent([5, 6, 7, 8], 2)
```

Which guess was wrong? That's the interesting one.

## 3. Find the problem

Write one sentence: "It goes wrong when ___, because ___."

<details><summary>I'm stuck</summary>

What is `-0`? So what does `scores[-0:]` really mean?

</details>

## 4. Fix it

Change `code.py`, then check your work:

```
python3 check.py 2
```

## 5. Talk about it

- Python didn't show an error. Is a wrong answer better or worse than a crash?
- Where could this cause trouble in a real app?
- What other numbers would you try?
