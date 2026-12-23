# Encapsulation, Abstraction and SOLID: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/08-encapsulation-abstraction-and-solid/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [stock_checks.py](stock_checks.py).

```python
from abc import ABC, abstractmethod


class Stock:
    def __init__(self, quantity: int) -> None:
        self._quantity = quantity

    @property
    def quantity(self) -> int:
        return self._quantity

    def remove(self, amount: int) -> None:
        if not 0 <= amount <= self._quantity:
            raise ValueError("invalid amount")
        self._quantity -= amount


class StockReader(ABC):
    @abstractmethod
    def available(self) -> int:
        """Return available quantity."""


def remaining(reader: StockReader) -> int:
    return reader.available()


class FakeReader(StockReader):
    def available(self) -> int:
        return 7


print("Fake reader:", remaining(FakeReader()))

stock = Stock(3)
try:
    stock.remove(4)
except ValueError as error:
    print("Rejected:", error)
print("Still in stock:", stock.quantity)
```

### Output

```text
Fake reader: 7
Rejected: invalid amount
Still in stock: 3
```

## Why it works

- The code is a shorter version of the example of the lesson, without the type checks. `remaining()` did not change: it only needs an object with `available()`.
- `remove()` checks before it subtracts. If it subtracted first, the error would leave the stock at -1.

## Answers

1. **Dependency inversion:** `remaining()` depends on the abstraction `StockReader`, and not on where the stock is kept.
2. **Liskov substitution:** the fake replaces the real reader because it keeps the promise of returning an integer.
3. **One cost:** there is one more class to read and keep, and to find the real behavior you must discover which reader is used. With only one reader and no plan for another, a direct call is simpler.
