def validate(number: int) -> None:
    if type(number) is not int:
        raise TypeError("number must be an integer")
    if not 0 <= number <= 100:
        raise ValueError("number must be from 0 to 100")


def _count_steps(number: int) -> int:
    if number == 0:
        return 0
    return 1 + _count_steps(number - 1)


def count_steps(number: int) -> int:
    validate(number)
    return _count_steps(number)


def count_steps_with_loop(number: int) -> int:
    validate(number)
    steps = 0
    while number > 0:
        number -= 1
        steps += 1
    return steps


for number in (0, 1, 4, 100):
    print(number, count_steps(number), count_steps_with_loop(number))

try:
    count_steps(-1)
except ValueError as error:
    print("Rejected:", error)
