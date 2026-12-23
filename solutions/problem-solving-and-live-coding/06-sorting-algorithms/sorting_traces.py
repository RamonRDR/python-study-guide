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
