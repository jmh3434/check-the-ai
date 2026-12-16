"""Check your fix for a lesson: python3 check.py 1"""

import sys
from copy import deepcopy
from importlib import import_module
from pathlib import Path

LESSONS = {
    path.name[1]: path.name for path in sorted((Path(__file__).parent / "lessons").glob("l[0-9]_*"))
}


def run_checks(checks, module):
    """Return a list of (call, expected, got, passed), one for each check."""
    results = []
    for name, args, expected in checks:
        call = f"{name}({', '.join(repr(arg) for arg in args)})"
        try:
            # Copy both ways, so code that changes a list can't change our results.
            got = deepcopy(getattr(module, name)(*deepcopy(args)))
            passed = type(got) is type(expected) and got == expected
            if isinstance(expected, (int, float)) and not isinstance(expected, bool):
                passed = got == expected and not isinstance(got, bool)
        except Exception as problem:
            got, passed = f"{type(problem).__name__}: {problem}", False
        results.append((call, expected, got, passed))
    return results


def main(argv):
    if len(argv) != 1 or argv[0] not in LESSONS:
        print(f"Pick a lesson from 1 to {len(LESSONS)}, like this: python3 check.py 1")
        return 2
    folder = LESSONS[argv[0]]
    checks = import_module(f"lessons.{folder}.checks").CHECKS
    results = run_checks(checks, import_module(f"lessons.{folder}.code"))
    for call, expected, got, passed in results:
        print(f"{'PASS' if passed else 'LOOK'}  {call}")
        if not passed:
            print(f"      expected {expected!r}, got {got if isinstance(got, str) else repr(got)}")
    missed = sum(not passed for *_, passed in results)
    if missed:
        nudge = "What do they have in common?" if missed > 1 else "What's different about it?"
        print(f"\n{missed} to look at. {nudge}")
        return 1
    print("\nAll good. Now go talk about it: step 5.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
