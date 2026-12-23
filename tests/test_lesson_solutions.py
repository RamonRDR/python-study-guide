"""Exercise solutions: in three languages, linked from the index, and equal to what the code does.

They are outside the lesson folders because the published lessons are locked byte for byte.
"""

from __future__ import annotations

import builtins
import contextlib
import io
from pathlib import Path
import re
import runpy
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SOLUTIONS = ROOT / "solutions"
PAGES = ("README.md", "README.pt-BR.md", "README.es.md")
FENCE = re.compile(r"^```(\w+)\n(.*?)^```$", re.M | re.S)

# Modules in which every lesson must have an answer to its exercise.
COMPLETE_MODULES = (
    "fundamentals",
    "comments-and-documentation",
    "strings-and-numbers",
    "collections",
    "program-flow",
    "functions",
)
# These lessons already show an answer in the exercise itself.
ANSWERED_IN_LESSON = {
    "comments-and-documentation/01-comments",
    "comments-and-documentation/02-docstrings",
    "comments-and-documentation/03-meaningful-names",
    "functions/05-type-hints",
    "program-flow/01-conditions-comparisons-and-boolean-logic",
    "strings-and-numbers/03-int-float-and-bool",
}
# What the user types in the interactive solutions.
TYPED = {
    "solutions/fundamentals/02-print-and-input/learning_check_in.py": ("Maya", "print()", "30"),
    "solutions/fundamentals/03-variables-and-naming/study_session.py": ("Maya", "Variables", "45"),
    "solutions/fundamentals/06-type-conversion/order_total.py": ("3", "2.5"),
}


def lessons() -> list[Path]:
    return sorted(path for path in ROOT.glob("*/[0-9][0-9]-*") if path.is_dir())


def solutions() -> list[Path]:
    return sorted(path for path in SOLUTIONS.glob("*/[0-9][0-9]-*") if path.is_dir())


def name(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def blocks(page: Path, language: str) -> list[str]:
    text = page.read_text(encoding="utf-8")
    return [body for kind, body in FENCE.findall(text) if kind == language]


def outline(page: Path) -> list[str]:
    """Return the heading levels, list markers and code of a page, without its prose."""
    text = page.read_text(encoding="utf-8")
    code = [kind + body for kind, body in FENCE.findall(text)]
    prose = FENCE.sub("", text)
    return re.findall(r"^(?:#+|-|\d+\.)(?= )", prose, re.M) + code


def run(path: Path) -> str:
    """Execute one solution and return what a person would see in the terminal."""
    typed = iter(TYPED.get(name(path), ()))

    def fake_input(prompt: str = "") -> str:
        answer = next(typed)
        print(prompt + answer)
        return answer

    output = io.StringIO()
    with patch.object(builtins, "input", fake_input), contextlib.redirect_stdout(output):
        runpy.run_path(str(path), run_name="__main__")
    if next(typed, None) is not None:
        raise AssertionError(f"{name(path)} did not read every typed answer")
    return output.getvalue()


class LessonSolutionTests(unittest.TestCase):
    def test_every_lesson_of_the_complete_modules_has_an_answer(self) -> None:
        published = {path.relative_to(SOLUTIONS).as_posix() for path in solutions()}
        expected = {name(path) for path in lessons() if path.parent.name in COMPLETE_MODULES}
        self.assertEqual(published & ANSWERED_IN_LESSON, set())
        self.assertEqual(expected - ANSWERED_IN_LESSON - published, set())

    def test_index_and_solutions_link_to_each_other(self) -> None:
        folders = {path.relative_to(SOLUTIONS).as_posix() for path in solutions()}
        for page in PAGES:
            index = (SOLUTIONS / page).read_text(encoding="utf-8")
            linked = re.findall(r"^- \[.+?\]\((.+)/" + re.escape(page) + r"\)", index, re.M)
            expected = folders | {"../" + lesson for lesson in ANSWERED_IN_LESSON}
            self.assertEqual(sorted(linked), sorted(expected))
            for lesson in sorted(folders):
                with self.subTest(lesson=lesson, page=page):
                    self.assertTrue((ROOT / lesson / page).is_file())
                    text = (SOLUTIONS / lesson / page).read_text(encoding="utf-8")
                    self.assertIn(f"](../../../{lesson}/{page})", text)

    def test_the_three_languages_have_the_same_structure(self) -> None:
        for solution in solutions():
            with self.subTest(solution=name(solution)):
                english, *others = [outline(solution / page) for page in PAGES]
                for other in others:
                    self.assertEqual(other, english)

    def test_pages_show_the_published_code_and_its_real_output(self) -> None:
        for solution in solutions():
            programs = sorted(solution.glob("*.py"))
            page = solution / PAGES[0]
            with self.subTest(solution=name(solution)):
                self.assertEqual(
                    sorted(blocks(page, "python")),
                    sorted(path.read_text(encoding="utf-8") for path in programs),
                )
                shown = [body.rstrip("\n") for body in blocks(page, "text")]
                self.assertEqual(sorted(shown), sorted(run(path).rstrip("\n") for path in programs))


if __name__ == "__main__":
    unittest.main()
