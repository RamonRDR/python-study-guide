# Algorithmic Complexity: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../problem-solving-and-live-coding/03-algorithmic-complexity/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [growth.py](growth.py).

```python
def count_matches(values: list[int], target: int) -> int:
    count = 0
    for value in values:
        if value == target:
            count += 1
    return count


def list_matches(values: list[int], target: int) -> list[int]:
    return [value for value in values if value == target]


for size in (4, 8, 16):
    scan = sum(1 for _ in range(size))
    two_scans = scan + sum(1 for _ in range(size))
    pairs = sum(1 for _ in range(size) for _ in range(size))
    halvings, remaining = 0, size
    while remaining > 1:
        remaining //= 2
        halvings += 1
    print(f"n={size}: scan {scan}, two scans {two_scans}, pairs {pairs}, halvings {halvings}")

same = [7] * 8
print(count_matches(same, 7), list_matches(same, 7))
```

### Output

```text
n=4: scan 4, two scans 8, pairs 16, halvings 2
n=8: scan 8, two scans 16, pairs 64, halvings 3
n=16: scan 16, two scans 32, pairs 256, halvings 4
8 [7, 7, 7, 7, 7, 7, 7, 7]
```

## Why it works

- From n = 4 to n = 8, the scan doubles, the pairs become four times larger and the halving gains one step.
- Two independent scans do 2n visits. When n doubles, 2n also only doubles. The constant 2 does not change the form of the growth, so the class is O(n). The pairs are O(n²) because one loop runs completely inside the other.
- Both functions visit n values. `count_matches()` keeps one number: O(1) of auxiliary space and of output. `list_matches()` can return n values, as in the example: the output is O(n), and the auxiliary space, without the output, is still O(1). Say which of the two you are counting.
