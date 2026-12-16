# Lesson 3: Real people type messy things

**The habit:** Ask what real data looks like.

## What we asked the AI

> Count the votes for each lunch choice. The votes come from a form where students type their answer.

It wrote [`code.py`](code.py) and told us:

> This uses a dictionary to keep a running count for each choice. It handles any number of choices.

## 1. Predict

Read the code. Don't run it yet. Write down what you think each line gives back.

| Code | My guess |
| --- | --- |
| `count_votes(["pizza", "tacos", "pizza"])` | |
| `count_votes(["Pizza", "pizza ", "PIZZA"])` | |
| `count_votes(["tacos", ""])` | |

## 2. Run it

From the main folder, start Python with `python3` and try each line:

```python
from importlib import import_module
count_votes = import_module("lessons.l3_votes.code").count_votes
count_votes(["pizza", "tacos", "pizza"])
```

Which guess was wrong? That's the interesting one.

## 3. Find the problem

Write one sentence: "It goes wrong when ___, because ___."

<details><summary>I'm stuck</summary>

Are `"Pizza"` and `"pizza "` the same string to Python? Are they the same to a person?

</details>

## 4. Fix it

Change `code.py`, then check your work:

```
python3 check.py 3
```

## 5. Talk about it

- The AI never asked about messy answers. Did our question give it a clue?
- Rewrite the question so the AI is more likely to get it right.
- Should "piza" count as pizza? What could go wrong if code decides that?
