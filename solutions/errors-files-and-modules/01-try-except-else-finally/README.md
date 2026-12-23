# Handling Exceptions with `try`, `except`, `else`, and `finally`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../errors-files-and-modules/01-try-except-else-finally/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [score_parser.py](score_parser.py).

```python
def parse_score(text: str) -> int | None:
    try:
        score = int(text)
    except ValueError:
        return None
    else:
        return score
    finally:
        print(f"Checked: {text!r}")


for text in ["85", "ninety", " 70 "]:
    score = parse_score(text)
    if score is None:
        print("Invalid score")
    else:
        print("Score:", score)
```

### Output

```text
Checked: '85'
Score: 85
Checked: 'ninety'
Invalid score
Checked: ' 70 '
Score: 70
```

## The possible paths

- Valid text: `try` → `else` → `finally` → the function returns the number.
- Invalid text: `try` stops at `int()` → `except` → `finally` → the function returns `None`.
- Another error, such as `TypeError` with a list: `try` → `finally` → the error continues to the caller.

## Why it works

- `finally` runs before the value leaves the function, so `Checked` appears before the result, in the two paths.
- The caller tests `is None`. With `if not score`, the valid score 0 would be treated as invalid.
- Extension: in the final design, remove the `print()` from `finally`. There is no resource to release, and a function that converts should not write to the screen. Keep `finally` for work such as closing a connection.
