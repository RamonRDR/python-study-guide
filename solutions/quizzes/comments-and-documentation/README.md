# Comments, Documentation, and Clean Code: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `hash-inside-string`

A # inside a quoted Python string begins a comment.

**Answer:** false

**Why:** A hash inside a string is part of the string; outside a string it can start a comment.

**Lesson:** [Comments in Python](../../../comments-and-documentation/01-comments/README.md)

## `docstring-first-statement`

A string literal used as the first statement in a function definition becomes its docstring.

**Answer:** true

**Why:** Python recognizes a docstring by its placement, not merely by triple quotes.

**Lesson:** [Docstrings in Python](../../../comments-and-documentation/02-docstrings/README.md)

## `docstring-runtime-attribute`

Fill \_\_\_\_ with the exact attribute name that exposes the function's docstring. Enter just the attribute name.

```python
def ping():
    """Check availability."""
    return True

description = ping.____
```

**Answer:** `__doc__`

**Why:** \_\_doc\_\_ exposes the docstring as a string when present.

**Lesson:** [Docstrings in Python](../../../comments-and-documentation/02-docstrings/README.md)

## `name-with-explicit-unit`

A timeout value is stored in milliseconds. Which name best makes the unit explicit?

- timeout
- timeout\_ms
- timeout\_seconds
- number

**Answer:** timeout\_ms

**Why:** timeout\_ms records both the meaning and the representation, reducing unit confusion.

**Lesson:** [Meaningful Names and Self-Explanatory Code](../../../comments-and-documentation/03-meaningful-names/README.md)

## `task-marker-no-runtime`

A TODO comment automatically schedules a Python task during execution.

**Answer:** false

**Why:** TODO is a human/tooling convention, not interpreter behavior.

**Lesson:** [Task Markers and Technical Follow-up](../../../comments-and-documentation/04-task-markers/README.md)

## `log-fallback-level`

A service falls back to cached data after a recoverable failure and continues in reduced capability. Which logging level best fits the guide?

- DEBUG
- INFO
- CRITICAL
- WARNING

**Answer:** WARNING

**Why:** WARNING signals an event worth attention when execution can continue, such as a fallback.

**Lesson:** [Comments versus Logging in Python](../../../comments-and-documentation/05-comments-vs-logging/README.md)

## `none-check-preserve-zero`

An optional count may be None or a nonnegative integer. Zero is valid. Which test detects absence without confusing it with zero?

- if not count:
- if count == 0:
- if count is None:
- if count is not None:

**Answer:** if count is None:

**Why:** Identity with None tests the sentinel specifically. A truthiness check also treats zero as falsy.

**Lesson:** [PEP 8 and Readability in Python](../../../comments-and-documentation/06-pep8-and-readability/README.md)

## `pep8-guidance-not-syntax`

Missing the two recommended blank lines between otherwise valid top-level functions is by itself a Python syntax error.

**Answer:** false

**Why:** PEP 8 offers style guidance; the interpreter does not reject that layout by itself.

**Lesson:** [PEP 8 and Readability in Python](../../../comments-and-documentation/06-pep8-and-readability/README.md)
