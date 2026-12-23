# Manual Programming & Engineering Practices: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `predict-before-execution`

Writing a small input and expected output by hand before executing helps reveal misunderstandings.

**Answer:** true

**Why:** An explicit prediction gives you evidence to compare with the actual result.

**Lesson:** [Manual Coding and Debugging](../../../manual-programming-practices/01-manual-coding-and-debugging/README.md)

## `traceback-diagnosis-first`

A function fails at runtime with a traceback. Which initial diagnostic approach matches the lesson?

- Catch every exception and ignore it.
- Rewrite the whole program immediately.
- Read the final exception and inspect the relevant frame.
- Change several lines at random.

**Answer:** Read the final exception and inspect the relevant frame.

**Why:** Read the exception type and message, identify the relevant frame, then inspect values and types.

**Lesson:** [Manual Coding and Debugging](../../../manual-programming-practices/01-manual-coding-and-debugging/README.md)

## `acceptance-observable-evidence`

Acceptance criteria connect requirements to observable expected behavior.

**Answer:** true

**Why:** Acceptance criteria turn requirements into outcomes that can be checked.

**Lesson:** [Specification-Driven Development](../../../manual-programming-practices/02-specification-driven-development/README.md)

## `sdd-exact-int-contract`

The reading-progress exercise accepts only exact built-in int values. What should remaining\_pages(True, 0) do?

- Return 1
- ValueError
- Return 0
- TypeError

**Answer:** TypeError

**Why:** True is bool, not exact int. The exercise deliberately rejects it with TypeError.

**Lesson:** [Specification-Driven Development](../../../manual-programming-practices/02-specification-driven-development/README.md)

## `sdd-type-before-range`

Under the documented reading-progress contract, total\_pages is -3 and pages\_read is "7". Which failure takes precedence?

- TypeError
- ValueError
- IndexError
- No exception

**Answer:** TypeError

**Why:** The contract checks exact types before ranges, so the string argument causes TypeError despite the negative total.

**Lesson:** [Specification-Driven Development](../../../manual-programming-practices/02-specification-driven-development/README.md)

## `tdd-red-first`

In Red, a test for missing behavior should be run before implementing that behavior.

**Answer:** true

**Why:** Observing the intended failure establishes that the test detects missing behavior.

**Lesson:** [Test-Driven Development](../../../manual-programming-practices/03-test-driven-development/README.md)

## `tdd-refactor-preserve-behavior`

All specified tests pass. You want to remove duplicated code without changing behavior. What should you do?

- Refactor and skip tests.
- Refactor in small steps and rerun the suite.
- Delete tests that fail after the change.
- Change the specified outputs without approval.

**Answer:** Refactor in small steps and rerun the suite.

**Why:** Refactor structure and rerun the suite to check that specified behavior remains unchanged.

**Lesson:** [Test-Driven Development](../../../manual-programming-practices/03-test-driven-development/README.md)

## `green-ci-not-complete-proof`

A passing CI run proves every requirement is correct, so code review and acceptance evidence are unnecessary.

**Answer:** false

**Why:** CI executes configured checks; review still compares the change with requirements, risks, edge cases and evidence.

**Lesson:** [Professional Python Workflow](../../../manual-programming-practices/04-professional-workflow/README.md)
