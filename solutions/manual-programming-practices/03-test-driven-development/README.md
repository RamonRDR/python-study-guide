# Test-Driven Development: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../manual-programming-practices/03-test-driven-development/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

The complete code is in the lesson: [implementation](../../../manual-programming-practices/03-test-driven-development/examples/reading_progress.py) and [tests](../../../manual-programming-practices/03-test-driven-development/examples/test_reading_progress.py). This page has the cycle to record and the answers.

## An example of the record

1. **Red:** `(20, 7)` stops with `NotImplementedError`. **Green:** `return total_pages - pages_read`.
2. **Already green:** `(20, 0)`, `(20, 20)` and `(0, 0)` pass without a change. They stay as protection.
3. **Red:** `(20, 21)` returns -1 and no exception appears. **Green:** the range check with `ValueError`.
4. **Red:** `(True, 0)` returns 1. **Green:** the exact type check, before the range check.
5. **Refactor:** group the boundary cases with `subTest()` and run everything again.

## What each defect makes fail

- **`+` in place of `-`:** `test_normal`, `test_boundaries` and `test_no_terminal_output`, which also checks the result.
- **Without the type check:** `test_invalid_types`, `test_type_error_precedes_value_error` and `test_reject_int_subclass`.
- **Without the range check:** only `test_invalid_ranges`.

## Answers

1. Tests check the examples that someone chose. An input that nobody thought of can still fail, the requirement itself can be wrong, and confusing code can pass everything. For this reason the review and the specification continue to be necessary.
