# Professional Python Workflow: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../manual-programming-practices/04-professional-workflow/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## An example of the change description

- **Title:** `feat: calculate remaining reading pages`.
- **Purpose:** show how many pages remain in a book. It implements R1 to R4 of `specification.md`.
- **Summary:** a pure function that checks types, checks ranges and subtracts. The ADR explains why it does not ask or print anything.
- **Evidence:** the exact command and the result that you saw, for example `python -m unittest discover -s . -p 'test_*.py' -v`, 7 tests, OK. AC1 to AC5 have a test.
- **Limitations:** only one book at a time, and only executed on your system. If the CI did not run, write that it did not run.
- **Out of scope:** percentages, a database and an interface.

## What the review should find

- Each requirement has code and a test, and there is no code without a requirement.
- `git diff main...HEAD` shows only the files of this change, without `.venv`, caches, secrets or personal data.
- The messages of the exceptions say what is accepted, and the names match the specification.

## If you did the optional practice

- The pull request shows one completed check of the workflow. Break a test on purpose, push it and see the check fail: this proves that the CI really runs the tests. Then undo it with a new commit.
- The merge happens after the review and the approval, not immediately after the green check.
