from functools import wraps


def make_counter():
    count = 0

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


def record_calls(records: list[str]):
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            records.append(function.__name__)
            return function(*args, **kwargs)

        return wrapper

    return decorate


first, second = make_counter(), make_counter()
print("Counters:", first(), first(), second())

calls: list[str] = []


@record_calls(calls)
def divide(total: int, parts: int) -> float:
    """Divide a total into equal parts."""
    return total / parts


print("Positional:", divide(6, 3))
print("Keyword:", divide(total=6, parts=2))
print("Metadata:", divide.__name__, "|", divide.__doc__)
try:
    divide(1, 0)
except ZeroDivisionError as error:
    print("Exception:", error)
print("Calls:", calls)
