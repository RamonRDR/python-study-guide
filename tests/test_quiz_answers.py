"""The quiz answer pages show every quiz and follow the canonical records."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import write_quiz_answers  # noqa: E402


class QuizAnswerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pages = write_quiz_answers.build_pages()

    def test_published_pages_follow_the_quiz_bank(self) -> None:
        self.assertEqual(write_quiz_answers.stale_pages(self.pages), [])

    def test_every_quiz_appears_once_in_each_language(self) -> None:
        index = json.loads((ROOT / "quizzes/quiz-index.json").read_text(encoding="utf-8"))
        expected = sorted(record["id"].removeprefix("quiz.") for record in index["records"])
        for filename in write_quiz_answers.PAGES.values():
            with self.subTest(filename=filename):
                text = "\n".join(
                    page for path, page in self.pages.items() if path.endswith("/" + filename)
                )
                self.assertEqual(sorted(re.findall(r"^## `(.+)`$", text, re.M)), expected)

    def test_formatting_characters_are_shown_as_text(self) -> None:
        self.assertEqual(write_quiz_answers.prose("Use *args and `a_b`"), r"Use \*args and `a_b`")
        self.assertEqual(write_quiz_answers.prose("__init__ < x"), r"\_\_init\_\_ \< x")


if __name__ == "__main__":
    unittest.main()
