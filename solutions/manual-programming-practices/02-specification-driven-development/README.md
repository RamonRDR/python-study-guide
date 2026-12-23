# Specification-Driven Development: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../manual-programming-practices/02-specification-driven-development/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

This example specifies `pages_per_day(total_pages, days)`. Your function will be another one: compare the parts of the specification.

## Solution

File: [pages_per_day.py](pages_per_day.py).

```python
def pages_per_day(total_pages: int, days: int) -> int:
    if type(total_pages) is not int or type(days) is not int:
        raise TypeError("both values must be integers")
    if total_pages < 0 or days < 1:
        raise ValueError("total_pages must be 0 or more and days must be 1 or more")
    return (total_pages + days - 1) // days


def outcome(total_pages: object, days: object) -> int | str:
    try:
        return pages_per_day(total_pages, days)
    except (TypeError, ValueError) as error:
        return type(error).__name__


criteria = [
    ((20, 7), 3),
    ((20, 5), 4),
    ((0, 5), 0),
    ((1, 1), 1),
    ((1, 30), 1),
    ((-1, 5), "ValueError"),
    ((20, 0), "ValueError"),
    (("20", 5), "TypeError"),
    ((20, 5.0), "TypeError"),
    ((20, True), "TypeError"),
    ((-1, "5"), "TypeError"),
]
for values, expected in criteria:
    assert outcome(*values) == expected, values
print(len(criteria), "criteria passed")
```

### Output

```text
11 criteria passed
```

## Requirements

- **R1:** return the pages to read each day to finish a book in the given days, rounded up.
- **R2:** accept only `int`, not `bool`. Any other type raises `TypeError`.
- **R3:** `total_pages` is 0 or more, and `days` is 1 or more. Otherwise, raise `ValueError`. The type error comes first.
- **Out of scope:** rest days, dates, pages already read and any screen output.

## Acceptance criteria

- **Normal:** (20, 7) gives 3, and (20, 5) gives 4.
- **Boundary:** (0, 5) gives 0, (1, 1) gives 1 and (1, 30) gives 1.
- **Invalid value:** (-1, 5) and (20, 0) raise `ValueError`.
- **Invalid type:** ("20", 5), (20, 5.0), (20, True) and (-1, "5") raise `TypeError`.

## Why it works

- Another person can implement this without a question. "Rounded up" is the decision that a short request usually forgets: with 20 pages and 7 days, 2 pages a day would not finish the book.
- **The request to accept `"20"`:** first ask why. If the text comes from a form, convert it there and keep the function strict. If the contract really changes, edit R2 and the invalid type criteria, change the tests and see them fail, and only then change the code.
