# Sorting Algorithms: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../problem-solving-and-live-coding/06-sorting-algorithms/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [sorting_traces.py](sorting_traces.py).

```python
from collections import Counter

Trace = list[list[int]]


def bubble_sort(values: list[int]) -> tuple[list[int], Trace]:
    result, trace = values.copy(), []
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        trace.append(result.copy())
        if not swapped:
            break
    return result, trace


def selection_sort(values: list[int]) -> tuple[list[int], Trace]:
    result, trace = values.copy(), []
    for start in range(len(result) - 1):
        smallest = start
        for index in range(start + 1, len(result)):
            if result[index] < result[smallest]:
                smallest = index
        result[start], result[smallest] = result[smallest], result[start]
        trace.append(result.copy())
    return result, trace


def insertion_sort(values: list[int]) -> tuple[list[int], Trace]:
    result, trace = values.copy(), []
    for index in range(1, len(result)):
        saved, gap = result[index], index
        while gap > 0 and result[gap - 1] > saved:
            result[gap] = result[gap - 1]
            gap -= 1
        result[gap] = saved
        trace.append(result.copy())
    return result, trace


def is_correct(source: list[int], result: list[int]) -> bool:
    in_order = all(left <= right for left, right in zip(result, result[1:]))
    return in_order and Counter(result) == Counter(source)


for sort in (bubble_sort, selection_sort, insertion_sort):
    print(sort.__name__, *sort([4, 2, 2, 1])[1])
    for source in ([], [1, 2, 3, 4], [4, 3, 2, 1], [4, 2, 2, 1]):
        before = source.copy()
        result, trace = sort(source)
        assert is_correct(source, result) and source == before
        print(" ", source, "passes:", len(trace))

print("Without the duplicate:", is_correct([4, 2, 2, 1], [1, 2, 4]))
```

### Output

```text
bubble_sort [2, 2, 1, 4] [2, 1, 2, 4] [1, 2, 2, 4]
  [] passes: 0
  [1, 2, 3, 4] passes: 1
  [4, 3, 2, 1] passes: 3
  [4, 2, 2, 1] passes: 3
selection_sort [1, 2, 2, 4] [1, 2, 2, 4] [1, 2, 2, 4]
  [] passes: 0
  [1, 2, 3, 4] passes: 3
  [4, 3, 2, 1] passes: 3
  [4, 2, 2, 1] passes: 3
insertion_sort [2, 4, 2, 1] [2, 2, 4, 1] [1, 2, 2, 4]
  [] passes: 0
  [1, 2, 3, 4] passes: 3
  [4, 3, 2, 1] passes: 3
  [4, 2, 2, 1] passes: 3
Without the duplicate: False
```

## Why it works

- On the sorted input, bubble needs one pass, because no swap happened. Selection and insertion make three passes, but insertion does only one comparison in each, and selection always examines the rest of the list.
- `[1, 2, 4]` is in ascending order, so a test of order alone would accept it, although one 2 was lost. `Counter` compares how many times each value appears. The last line shows that the complete test rejects it.
- The copy at the start protects the list of the caller, and the `assert` confirms it.
