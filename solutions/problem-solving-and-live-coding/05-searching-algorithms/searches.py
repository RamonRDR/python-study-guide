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
