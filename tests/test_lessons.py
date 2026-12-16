"""Keeps the lessons honest: every AI version must be wrong, and every solution must be right."""

import sys
import unittest
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from check import LESSONS, main, run_checks  # noqa: E402


class Lessons(unittest.TestCase):
    def results(self, folder, module):
        checks = import_module(f"lessons.{folder}.checks").CHECKS
        return [passed for *_, passed in run_checks(checks, import_module(module))]

    def test_there_are_five(self):
        self.assertEqual(list(LESSONS), ["1", "2", "3", "4", "5"])

    def test_ai_code_looks_right_but_is_not(self):
        for folder in LESSONS.values():
            with self.subTest(folder):
                results = self.results(folder, f"lessons.{folder}.code")
                self.assertTrue(results[0], "the first example should work, that's the trap")
                self.assertFalse(all(results))

    def test_solutions_pass(self):
        for folder in LESSONS.values():
            with self.subTest(folder):
                self.assertTrue(all(self.results(folder, f"solutions.{folder}")))

    def test_bad_lesson_number_gets_help(self):
        self.assertEqual(main(["9"]), 2)


if __name__ == "__main__":
    unittest.main()
