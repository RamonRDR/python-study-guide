# Numeric Built-ins: `round()`, `abs()`, `min()`, `max()`, and `sum()`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../strings-and-numbers/04-numeric-builtins/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [numeric_report.py](numeric_report.py).

```python
measurements = [12.5, -3.2, 8.75, 4.0]

minimum = min(measurements)
maximum = max(measurements)
total = sum(measurements)

print("Minimum:", minimum)
print("Maximum:", maximum)
print("Total:", total)
print("Minimum magnitude:", abs(minimum))
print("Rounded total:", round(total, 1))
print("Range width:", maximum - minimum)

empty_measurements = []
print("Empty minimum:", min(empty_measurements, default=None))
print("Empty maximum:", max(empty_measurements, default=None))
```

### Output

```text
Minimum: -3.2
Maximum: 12.5
Total: 22.05
Minimum magnitude: 3.2
Rounded total: 22.1
Range width: 15.7
Empty minimum: None
Empty maximum: None
```

## Why it works

- The minimum and the maximum are stored because the program uses each one twice.
- `abs()` removes the sign: it gives the distance from zero.
- In the stretch exercise, `None` says "there are no measurements". The default `0` would be wrong here, because zero is a possible measurement and nobody could tell the difference.
- For a list of prices to add, `0` makes sense, and `sum([])` already returns it.
