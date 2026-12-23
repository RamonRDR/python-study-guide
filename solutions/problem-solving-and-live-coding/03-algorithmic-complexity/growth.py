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
