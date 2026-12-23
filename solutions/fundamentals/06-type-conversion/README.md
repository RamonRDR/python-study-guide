# Type Conversion: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../fundamentals/06-type-conversion/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [order_total.py](order_total.py).

```python
quantity = int(input("Quantity: "))
price = float(input("Price: "))

total = quantity * price
print("Total:", total)
```

### Example session

The text after each question was typed by the user.

```text
Quantity: 3
Price: 2.5
Total: 7.5
```

## Incompatible text

- With `three` as the quantity, the program stops at the first line with `ValueError: invalid literal for int() with base 10: 'three'`.
- With `2.5` as the quantity, there is also a `ValueError`: `int()` does not accept text with a decimal part.
- With `2,5` as the price, `float()` fails too, because Python expects a point.

## Why it works

- `input()` always returns text, so each answer is converted before the calculation.
- The quantity is a count, so it uses `int()`. The price can have a decimal part, so it uses `float()`.
- An `int` multiplied by a `float` gives a `float`. For real money, a later chapter shows `Decimal`.
