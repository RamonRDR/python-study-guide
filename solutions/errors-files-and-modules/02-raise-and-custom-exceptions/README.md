# Raising and Custom Exceptions: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../errors-files-and-modules/02-raise-and-custom-exceptions/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [session_validator.py](session_validator.py).

```python
class StudySessionError(Exception):
    """Report invalid data of a study session."""


def parse_minutes(text: str) -> int:
    try:
        return int(text)
    except ValueError as error:
        raise StudySessionError("minutes must be an integer") from error


def validate_session(minutes: int, topic: str) -> tuple[int, str]:
    if minutes <= 0:
        raise ValueError("minutes must be greater than zero")
    if not topic.strip():
        raise StudySessionError("topic must not be empty")
    return minutes, topic


cases = [("30", "exceptions"), ("0", "exceptions"), ("30", "   "), ("half", "exceptions")]

for minutes_text, topic in cases:
    try:
        session = validate_session(parse_minutes(minutes_text), topic)
    except ValueError as error:
        print("Invalid value:", error)
    except StudySessionError as error:
        print("Invalid session:", error)
        print("  Original cause:", repr(error.__cause__))
    else:
        print("Valid session:", session)
```

### Output

```text
Valid session: (30, 'exceptions')
Invalid value: minutes must be greater than zero
Invalid session: topic must not be empty
  Original cause: None
Invalid session: minutes must be an integer
  Original cause: ValueError("invalid literal for int() with base 10: 'half'")
```

## The path of each input

- `("30", "exceptions")`: converts → validates → returns the tuple → `else`.
- `("0", "exceptions")`: converts → `validate_session()` raises `ValueError` → first `except`.
- `("30", "   ")`: converts → `validate_session()` raises `StudySessionError` → second `except`.
- `("half", "exceptions")`: `int()` fails → the helper translates the error → second `except`. `validate_session()` never runs.

## Why it works

- `from error` keeps the original exception in `__cause__`. The person who reads the message sees the rule, and the person who fixes the program still sees the cause.
- `StudySessionError` inherits from `Exception`, not from `ValueError`. For this reason the two `except` clauses never compete.
- Extra challenge: translating is a good choice when the text comes from outside, because the caller handles one error of the domain and does not need to know that `int()` is used. Exposing `ValueError` is acceptable for a small internal helper. The choice defines the boundary: after it, other code depends on that exception.
