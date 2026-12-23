# Engineering Decimal Precision and Rounding Contracts: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../standard-library/08-decimal/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [measurement_price.py](measurement_price.py).

```python
from dataclasses import dataclass
from decimal import (
    ROUND_HALF_UP,
    Context,
    Decimal,
    DecimalException,
    Inexact,
    Rounded,
    getcontext,
    localcontext,
)

CENT = Decimal("0.01")


@dataclass(frozen=True)
class Price:
    amount: Decimal
    inexact: bool
    rounded: bool


def read_number(text: str) -> Decimal:
    try:
        number = Decimal(text)
    except DecimalException as error:
        raise ValueError(f"not a decimal number: {text!r}") from error
    if not number.is_finite():
        raise ValueError(f"not a finite number: {text!r}")
    return number


def read_unit_price(text: str) -> Decimal:
    number = read_number(text)
    with localcontext(prec=28) as context:
        context.traps[Inexact] = True
        try:
            return number.quantize(CENT)
        except DecimalException as error:
            raise ValueError(f"not a price with two decimal places: {text!r}") from error


def calculate_price(
    unit_price: str, quantity: str, adjustment: str, context: Context | None = None
) -> Price:
    price = read_unit_price(unit_price)
    amount, rate = read_number(quantity), read_number(adjustment)

    chosen = context or Context(prec=28, rounding=ROUND_HALF_UP)
    if chosen.prec < 20:
        raise ValueError("the context needs at least 20 digits")
    with localcontext(chosen) as active:
        active.clear_flags()
        total = price * amount * (1 + rate)
        inexact, rounded = active.flags[Inexact], active.flags[Rounded]
        return Price(total.quantize(CENT, rounding=ROUND_HALF_UP), inexact, rounded)


def main() -> None:
    precision_before = getcontext().prec
    cases = [
        ("19.90", "3", "0.075"),
        ("0.10", "1.25", "0"),
        ("19.90", "0.3333333333333333333333333333", "0.075"),
        ("1.500", "2", "0"),
        ("1.505", "2", "0"),
        ("NaN", "2", "0"),
    ]
    for case in cases:
        try:
            result = calculate_price(*case)
        except ValueError as error:
            print("Rejected:", error)
        else:
            print(f"{result.amount} (inexact: {result.inexact}, rounded: {result.rounded})")

    assert calculate_price("0.10", "1.25", "0").amount == Decimal("0.13")
    print("Context unchanged:", getcontext().prec == precision_before)


if __name__ == "__main__":
    main()
```

### Output

```text
64.18 (inexact: False, rounded: False)
0.13 (inexact: False, rounded: False)
7.13 (inexact: True, rounded: True)
3.00 (inexact: False, rounded: False)
Rejected: not a price with two decimal places: '1.505'
Rejected: not a finite number: 'NaN'
Context unchanged: True
```

## Extension challenges

- **Non-finite values:** `read_number()` rejects `NaN` and infinities.
- **Midpoint:** 0.10 × 1.25 is exactly 0.125. `ROUND_HALF_UP` gives 0.13, and `ROUND_HALF_EVEN` would give 0.12. The `assert` protects the choice.
- **Explicit context:** the last parameter accepts one, and a precision below 20 is rejected.
- **External representation:** send the amount as text with two decimal places, `str(result.amount)`, and name the currency in another field. A JSON number may become a `float` on the other side.

## Why it works

- The values come from text, so `Decimal` receives exactly what the person wrote. `Decimal(19.9)` would receive the binary approximation.
- `1.500` is accepted because only a zero is lost. `1.505` loses information, so the trapped `Inexact` becomes an error.
- The flags are read before the last `quantize()`. They describe the calculation, not the final rounding: only the third case needed more than 28 digits.
- `localcontext()` works on a copy, and the last line confirms that the original precision is still there.
