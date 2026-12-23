# Functions Working Together: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../functions/08-functions-working-together/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [reading_summary.py](reading_summary.py).

```python
def calculate_total_pages(chapters: list[int]) -> int:
    return sum(chapters)


def classify_reading(total_pages: int) -> str:
    if total_pages >= 100:
        return "long"
    return "short"


def build_reading_summary(book: str, chapters: list[int]) -> str:
    total_pages = calculate_total_pages(chapters)
    category = classify_reading(total_pages)
    return f"{book}: {total_pages} pages ({category})"


print(build_reading_summary("Python Notes", [35, 40, 45]))
```

### Output

```text
Python Notes: 120 pages (long)
```

## Trace of the calls

- `build_reading_summary("Python Notes", [35, 40, 45])` starts and calls `calculate_total_pages([35, 40, 45])`, which returns `120`.
- It then calls `classify_reading(120)`, which returns `"long"`.
- It builds the text and returns it. Only then does `print()` show the text.

## Why it works

- Each function has one job, so you can test the limit of 100 without a book or a list.
- The total is calculated once and used twice.
