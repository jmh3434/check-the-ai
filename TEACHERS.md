# Teacher notes

**Who it's for:** students who know Python functions, lists, loops and dictionaries. They should fit high school and beginner bootcamp classes.

**Time:** plan on 30 to 45 minutes a lesson. These haven't been tried in a classroom yet, so treat that as a guess.

## The goal

By the end, a student can look at code an AI wrote and:

1. Predict what it does before running it
2. Pick inputs that are likely to break it
3. Explain in one sentence why it's wrong
4. Fix it and show that the fix works

## How to run a lesson

1. **Predict alone (5 min).** Writing the guess down matters. It's hard to be surprised if you never committed to an answer.
2. **Compare with a partner (5 min).** Ask them to find one guess they disagree on.
3. **Run it and find the problem (10 min).** Let them be stuck for a bit before the hint.
4. **Fix and check (10 min).**
5. **Talk about it (10 min).** This is the real lesson. If you're short on time, skip the fix instead.

## What students often think

| They might say | Try asking |
| --- | --- |
| "It worked, so it's right." | "What did you try? What didn't you try?" |
| "The AI said it works for any list." | "How would it know?" |
| "The tests pass." | "Who wrote the tests?" |
| "So AI is bad at coding." | "Which parts did it get right? What did we forget to tell it?" |

That last one matters. The goal isn't to distrust AI. It's to check it.

## A quick way to check understanding

Give them a new function from any AI tool. Ask for two inputs they'd try first and why. A strong answer names a reason, like "zero, because slicing from the end does something odd there."

Solutions are in [`solutions/`](solutions).
