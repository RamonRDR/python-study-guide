# Closures and Decorators: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/12-closures-and-decorators/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [decorated_calls.py](decorated_calls.py).

```python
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
```

### Output

```text
Counters: 1 2 1
Positional: 2.0
Keyword: 3.0
Metadata: divide | Divide a total into equal parts.
Exception: division by zero
Calls: ['divide', 'divide', 'divide']
```

## Why it works

- Each call of `make_counter()` creates another `count`, so the second counter starts at 1.
- `*args, **kwargs` passes on both forms of call, and `return` gives back the result. Without this `return`, every decorated function would return `None`.
- `wraps()` keeps the name and the documentation. Without it, `divide.__name__` would be `wrapper`.

## Answers

1. If the wrapper caught the exception, the caller would receive `None` and continue with a wrong value, far from the cause. Who wrote `divide()` did not ask for this change. An exception should disappear only when handling it is the declared purpose of the decorator.
