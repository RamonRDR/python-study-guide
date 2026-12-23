def pages_per_day(total_pages: int, days: int) -> int:
    if type(total_pages) is not int or type(days) is not int:
        raise TypeError("both values must be integers")
    if total_pages < 0 or days < 1:
        raise ValueError("total_pages must be 0 or more and days must be 1 or more")
    return (total_pages + days - 1) // days


def outcome(total_pages: object, days: object) -> int | str:
    try:
        return pages_per_day(total_pages, days)
    except (TypeError, ValueError) as error:
        return type(error).__name__


criteria = [
    ((20, 7), 3),
    ((20, 5), 4),
    ((0, 5), 0),
    ((1, 1), 1),
    ((1, 30), 1),
    ((-1, 5), "ValueError"),
    ((20, 0), "ValueError"),
    (("20", 5), "TypeError"),
    ((20, 5.0), "TypeError"),
    ((20, True), "TypeError"),
    ((-1, "5"), "TypeError"),
]
for values, expected in criteria:
    assert outcome(*values) == expected, values
print(len(criteria), "criteria passed")
