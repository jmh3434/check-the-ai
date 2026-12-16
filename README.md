# Check the AI's Work

Five short Python lessons about a skill that matters more now that AI can write the code: figuring out if it's right.

[![CI](https://github.com/jmh3434/check-the-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/jmh3434/check-the-ai/actions/workflows/ci.yml)

In each lesson, someone asks an AI for a function. The code looks good, the explanation sounds sure, and the first example works. Then it goes wrong. Students predict what it does, run it, find the problem, fix it, and talk about how they could have caught it sooner.

## Lessons

| # | Lesson | The habit | Python used |
| --- | --- | --- | --- |
| 1 | [It runs, but is it right?](lessons/l1_average/README.md) | Try a second example | Division, empty lists |
| 2 | [Check the edges](lessons/l2_recent/README.md) | Try zero, one and too many | Slicing |
| 3 | [Real people type messy things](lessons/l3_votes/README.md) | Ask what real data looks like | Strings, dictionaries |
| 4 | [Run it twice](lessons/l4_cart/README.md) | Run it more than once | Default arguments |
| 5 | [Who checks the tests?](lessons/l5_leap/README.md) | Check the answer somewhere else | Testing, logic |

Teaching this? Start with the [teacher notes](TEACHERS.md).

## Get started

You need Python 3.9 or newer. There's nothing to install.

```
git clone https://github.com/jmh3434/check-the-ai
cd check-the-ai
python3 check.py 1
```

You'll see what's wrong with the first one. Open [lesson 1](lessons/l1_average/README.md) and go figure out why.

## Why I made this

I've taught people to code, and I use AI to write code every day. It's fast, and it can be wrong and sound sure. One tool I built with it worked, but a review caught it pulling item descriptions from the wrong place. Nothing crashed. Someone had to look.

I think students should get to practice that part.

## How it's built

The tests check the lessons themselves. Every AI version has to get the first example right and still be wrong, and every solution has to pass. If I edit a lesson and break the trap, the tests catch it.

I wrote the "AI" code on purpose, with Claude Code's help, so each lesson has one clear thing to find. These are common mistakes, not quotes from a real chat.

Built by [James Hunt](https://github.com/jmh3434) with Claude Code. Found a mistake? Open an issue. That's kind of the point.
