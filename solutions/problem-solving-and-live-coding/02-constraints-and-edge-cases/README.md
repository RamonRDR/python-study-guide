# Constraints and Edge Cases: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../problem-solving-and-live-coding/02-constraints-and-edge-cases/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [locker.py](locker.py).

```python
MAXIMUM_WEIGHT = 10


def fits_in_locker(weight: int) -> bool:
    if type(weight) is not int:
        raise TypeError("weight must be an integer")
    if weight < 0:
        raise ValueError("weight cannot be negative")
    return 1 <= weight <= MAXIMUM_WEIGHT


def outcome(weight: object) -> bool | str:
    try:
        return fits_in_locker(weight)
    except (TypeError, ValueError) as error:
        return type(error).__name__


for weight in (-1, 0, 1, 5, 10, 11, 2.5, True, "5"):
    print(repr(weight), outcome(weight))
```

### Output

```text
-1 ValueError
0 False
1 True
5 True
10 True
11 False
2.5 TypeError
True TypeError
'5' TypeError
```

## Boundary table

| Weight | Expected |
| --- | --- |
| -1 | `ValueError` |
| 0 | `False` |
| 1 | `True` |
| 5 | `True` |
| 10 | `True` |
| 11 | `False` |
| 2.5 | `TypeError` |
| `True` | `TypeError` |
| `"5"` | `TypeError` |

## Why it works

- This solution chose that 0 and 11 are real weights that the locker refuses, so they return `False`. A negative weight does not exist, so it is an error. Another policy is acceptable if you write it before the code.
- The weights 1 and 10 detect a change from `<=` to `<`: they would return `False`. The weight 5 gives `True` with both operators, so a typical value alone reveals nothing about the limits.
