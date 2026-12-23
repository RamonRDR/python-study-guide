from itertools import combinations


def count_labels(labels: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return counts


def has_pair(values: list[int], target: int) -> bool:
    left, right = 0, len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return True
        if total < target:
            left += 1
        else:
            right -= 1
    return False


def best_window(values: list[int], size: int) -> int:
    if type(size) is not int:
        raise TypeError("size must be an integer")
    if not 1 <= size <= len(values):
        raise ValueError("size must be from 1 to the length of the list")
    current = 0
    for index in range(size):
        current += values[index]
    best = current
    for index in range(size, len(values)):
        current += values[index] - values[index - size]
        best = max(best, current)
    return best


def has_pair_slow(values: list[int], target: int) -> bool:
    return any(left + right == target for left, right in combinations(values, 2))


def best_window_slow(values: list[int], size: int) -> int:
    return max(sum(values[start : start + size]) for start in range(len(values) - size + 1))


print(count_labels(["a", "b", "a"]), count_labels([]))

for values, target in (([1, 3, 6, 8], 9), ([1, 3, 6, 8], 5), ([4, 4], 8), ([4], 8)):
    result = has_pair(values, target)
    assert result == has_pair_slow(values, target)
    print(values, target, result)

for values, size in (([4, -1, 3, 2], 2), ([-5, -2, -9], 2), ([4, -1, 3, 2], 4)):
    result = best_window(values, size)
    assert result == best_window_slow(values, size)
    print(values, size, result)
