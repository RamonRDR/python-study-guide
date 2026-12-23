MAXIMUM_WEIGHT = 10


def fits_in_locker(weight: int) -> bool:
    if type(weight) is not int:
        raise TypeError("weight must be an integer")
    if weight < 0:
        raise ValueError("weight cannot be negative")
    return 1 <= weight <= MAXIMUM_WEIGHT


def outcome(weight: object) -> bool | str:
    try:
        return fits_in_locker(weight)
    except (TypeError, ValueError) as error:
        return type(error).__name__


for weight in (-1, 0, 1, 5, 10, 11, 2.5, True, "5"):
    print(repr(weight), outcome(weight))
