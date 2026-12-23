# Searching Algorithms: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../problem-solving-and-live-coding/05-searching-algorithms/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [searches.py](searches.py).

```python
def linear_search(values: list[int], target: int) -> int:
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values: list[int], target: int, trace: list[str] | None = None) -> int:
    left, right = 0, len(values)
    while left < right:
        if trace is not None:
            trace.append(f"[{left},{right})")
        middle = (left + right) // 2
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle
    if trace is not None:
        trace.append(f"[{left},{right})")
    if left < len(values) and values[left] == target:
        return left
    return -1


values = [2, 4, 4, 7, 9]
for target in (1, 10, 4):
    trace: list[str] = []
    print(target, binary_search(values, target, trace), " ".join(trace))

for values, target in (([], 5), ([5], 5), ([5], 4), ([3, 3, 3], 3)):
    print(values, target, linear_search(values, target), binary_search(values, target))

unsorted = [9, 2, 7]
print(unsorted, 9, linear_search(unsorted, 9), binary_search(unsorted, 9))
```

### Output

```text
1 -1 [0,5) [0,2) [0,1) [0,0)
10 -1 [0,5) [3,5) [5,5)
4 1 [0,5) [0,2) [0,1) [1,1)
[] 5 -1 -1
[5] 5 0 0
[5] 4 -1 -1
[3, 3, 3] 3 0 0
[9, 2, 7] 9 0 -1
```

## Why it works

- Target 1 always moves the right limit until `[0,0)`: position 0 exists but holds 2, so the answer is -1. Target 10 always moves the left limit until `[5,5)`: position 5 does not exist, and `left < len(values)` prevents the access.
- With equal values, both functions return the first position, because the binary search continues to the left when it finds the target.
- The last line shows the unsorted list: 9 is there, and the binary search says -1. It discards half of the list because the order guarantees that the target cannot be in it. Without the order, there is no guarantee, so any answer is outside the contract, even when it happens to be right.
