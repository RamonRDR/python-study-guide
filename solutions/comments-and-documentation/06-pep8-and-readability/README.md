# PEP 8 and Readability in Python: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../comments-and-documentation/06-pep8-and-readability/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [discounted_average.py](discounted_average.py).

```python
from collections.abc import Sequence


def calculate_discounted_average(
    prices: Sequence[float] | None,
    discount_rate: float,
    apply_discount: bool = False,
) -> float:
    """Return the average price, with an optional discount, or 0 without prices."""
    if not prices:
        return 0

    average_price = sum(prices) / len(prices)
    if apply_discount:
        average_price -= average_price * discount_rate

    return average_price


print(calculate_discounted_average([10, 20, 30], 0.1))
print(calculate_discounted_average([10, 20, 30], 0.1, apply_discount=True))
print(calculate_discounted_average([], 0.1))
print(calculate_discounted_average(None, 0.1))
```

### Output

```text
20.0
18.0
0
0
```

## Why it works

- `if not prices` replaces the two checks: both `None` and an empty list are false. Returning early removes the nesting.
- The empty input still returns `0`, as before. A new function could raise an error, but a refactoring must keep the behavior.
- The type hint says `Sequence`, because the function uses `len()`. A generator does not have a length and would fail, as in the original.
- One small difference: `z == True` also accepted `1` but not `"yes"`; `if apply_discount` accepts any true value. The `bool` hint tells the caller what to send. There is no other deviation from the style rules.
