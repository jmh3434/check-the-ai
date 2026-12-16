# Lesson 4: Run it twice

**The habit:** Run it more than once.

## What we asked the AI

> Write a function that adds an item to a shopping cart. If there is no cart yet, start a new one.

It wrote [`code.py`](code.py) and told us:

> The cart defaults to an empty list, so if you leave it out you get a new cart.

## 1. Predict

Read the code. Don't run it yet. Write down what you think each line gives back.

| Code | My guess |
| --- | --- |
| `add_to_cart("apple")` | |
| `add_to_cart("bread")` | |
| `add_to_cart("milk", ["eggs"])` | |

## 2. Run it

From the main folder, start Python with `python3` and try each line:

```python
from importlib import import_module
add_to_cart = import_module("lessons.l4_cart.code").add_to_cart
add_to_cart("apple")
```

Which guess was wrong? That's the interesting one.

## 3. Find the problem

Write one sentence: "It goes wrong when ___, because ___."

<details><summary>I'm stuck</summary>

Python makes the default list once, when it reads the function. It doesn't make a new one each time you call it. So who is sharing that list?

</details>

## 4. Fix it

Change `code.py`, then check your work:

```
python3 check.py 4
```

## 5. Talk about it

- The first call was right. Why did the second one go wrong?
- Imagine two customers in an online store. What would the second one see?
- The AI's explanation was wrong too. How could you have checked it?
