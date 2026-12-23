# Recursion: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../problem-solving-and-live-coding/04-recursion/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [countdown.py](countdown.py).

```python
def validate(number: int) -> None:
    if type(number) is not int:
        raise TypeError("number must be an integer")
    if not 0 <= number <= 100:
        raise ValueError("number must be from 0 to 100")


def _count_steps(number: int) -> int:
    if number == 0:
        return 0
    return 1 + _count_steps(number - 1)


def count_steps(number: int) -> int:
    validate(number)
    return _count_steps(number)


def count_steps_with_loop(number: int) -> int:
    validate(number)
    steps = 0
    while number > 0:
        number -= 1
        steps += 1
    return steps


for number in (0, 1, 4, 100):
    print(number, count_steps(number), count_steps_with_loop(number))

try:
    count_steps(-1)
except ValueError as error:
    print("Rejected:", error)
```

### Output

```text
0 0 0
1 1 1
4 4 4
100 100 100
Rejected: number must be from 0 to 100
```

## Trace for n = 4

- Going down, the calls wait: `4 + sum(3)`, `3 + sum(2)`, `2 + sum(1)`, `1 + sum(0)`.
- The base case `sum(0)` returns 0 without another call. At this moment, five calls are open.
- Coming back, the values are 0, 1, 3, 6 and 10.

## Why it works

- Each call receives an integer one unit smaller. A nonnegative integer that always decreases by one must arrive at 0, which is the base case. This is the proof of progress.
- With -1, the values would be -2, -3 and so on, moving away from 0 until `RecursionError`. The check stops this before the first call.
- The two versions take n steps. The recursive one keeps n + 1 calls open, O(n) of space, and the loop keeps two numbers, O(1). For this problem, prefer the loop.
