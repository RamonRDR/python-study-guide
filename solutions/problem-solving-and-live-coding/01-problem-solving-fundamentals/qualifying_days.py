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
