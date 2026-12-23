# `range()`, `enumerate()`, and `zip()`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../program-flow/05-range-enumerate-and-zip/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_schedule.py](study_schedule.py).

```python
topics = ["strings", "collections", "flow"]
minutes = [20, 35, 30]

for number, (topic, duration) in enumerate(zip(topics, minutes, strict=True), start=1):
    print(f"{number}. {topic} - {duration} min")

for remaining in range(3, 0, -1):
    print(remaining)
print("Start")
```

### Output

```text
1. strings - 20 min
2. collections - 35 min
3. flow - 30 min
3
2
1
Start
```

## Why it works

- `zip()` creates pairs and `enumerate()` adds a number to each pair, so the target has the form `number, (topic, duration)`. The parentheses are necessary.
- With `strict=True`, lists of different lengths raise `ValueError`. Without it, the extra item would disappear without a warning.
- `range(3, 0, -1)` stops before 0. `Start` is outside the loop, so it appears once.
