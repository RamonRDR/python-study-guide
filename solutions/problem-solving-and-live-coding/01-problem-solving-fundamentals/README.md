# Problem-Solving Fundamentals: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../problem-solving-and-live-coding/01-problem-solving-fundamentals/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [qualifying_days.py](qualifying_days.py).

```python
def count_qualifying_days(minutes_by_day: list[int], goal: int = 20) -> int:
    days = 0
    for minutes in minutes_by_day:
        if minutes >= goal:
            days += 1
    return days


cases = [
    ([12, 20, 25], 2),
    ([20, 5, 20, 19], 2),
    ([], 0),
    ([1, 2], 0),
]
for minutes_by_day, expected in cases:
    result = count_qualifying_days(minutes_by_day)
    print(minutes_by_day, result, result == expected)
```

### Output

```text
[12, 20, 25] 2 True
[20, 5, 20, 19] 2 True
[] 0 True
[1, 2] 0 True
```

## Examples and plan

- `[12, 20, 25]` with the goal 20: 20 and 25 qualify, so the answer is 2.
- `[20, 5, 20, 19]`: the two values 20 qualify, and 19 does not. The answer is 2.
- Pseudocode: start the count at zero; for each value, if it is at least the goal, add one; return the count.

## Why it works

- The filter is the same in the two contracts. What changes is the unit of the answer: `total += minutes` adds minutes and gives 45, and `days += 1` counts days and gives 2.
- The value 20 tests the limit, and 19 stands just below it. The empty list gives zero without a special case.
