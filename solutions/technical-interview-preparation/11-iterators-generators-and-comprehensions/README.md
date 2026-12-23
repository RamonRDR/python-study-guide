# Iterators, Generators and Comprehensions: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/11-iterators-generators-and-comprehensions/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [recorded_stream.py](recorded_stream.py).

```python
from collections.abc import Iterable, Iterator


def recorded(values: Iterable[int], consumed: list[int]) -> Iterator[int]:
    for value in values:
        consumed.append(value)
        yield value


def eligible_rows(rows: Iterable[int], minimum: int) -> Iterator[int]:
    for row in rows:
        if row >= minimum:
            yield row


consumed: list[int] = []
stream = eligible_rows(recorded([0, 3, 1, 4], consumed), 3)
print("Before next:", consumed)
print("First:", next(stream), "consumed:", consumed)
print("Rest:", list(stream), "consumed:", consumed)
print("Exhausted:", list(stream), next(stream, "no more values"))
print("Empty input:", list(eligible_rows([], 3)))
```

### Output

```text
Before next: []
First: 3 consumed: [0, 3]
Rest: [4] consumed: [0, 3, 1, 4]
Exhausted: [] no more values
Empty input: []
```

## Why it works

- Creating the generator consumes nothing. The first `next()` reads 0, discards it, reads 3 and stops there.
- An exhausted generator stays exhausted. To go through the data again, create another generator from the source.

## Answers

1. For a large stream, `[row for row in rows if row >= 3]` reads everything and keeps every result before you receive the first. The generator delivers the first as soon as it finds it and keeps one row at a time.
2. A list is justified when you need the length, an index, to go through the data more than once or to sort, and when the source will be closed before the use.
