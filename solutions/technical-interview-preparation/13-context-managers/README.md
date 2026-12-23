# Context Managers: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/13-context-managers/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [failed_session.py](failed_session.py).

```python
from contextlib import contextmanager


@contextmanager
def managed_session(events: list[str], can_open: bool = True):
    if not can_open:
        raise ConnectionError("could not open")
    events.append("open")
    try:
        yield events
    finally:
        events.append("close")


def session_with_finally(events: list[str]) -> None:
    events.append("open")
    try:
        events.append("work")
    finally:
        events.append("close")


events: list[str] = []
try:
    with managed_session(events) as session:
        session.append("work")
        raise RuntimeError("failure in the body")
except RuntimeError as error:
    print("Propagated:", error)
print(events, "closed", events.count("close"), "time")

events = []
try:
    with managed_session(events, can_open=False):
        events.append("work")
except ConnectionError as error:
    print("Propagated:", error)
print(events)

events = []
session_with_finally(events)
print(events)
```

### Output

```text
Propagated: failure in the body
['open', 'work', 'close'] closed 1 time
Propagated: could not open
[]
['open', 'work', 'close']
```

## Why it works

- The exception enters the generator at the `yield`. `finally` records `close` and does not catch the error, so it continues to the caller.
- When the entry fails, the body does not run and `finally` was not reached, so there is no `close`. This is right: nothing was opened. If the entry acquires two resources and the second fails, the entry itself must release the first.
- `try`/`finally` has the same effect and is enough for one place. The manager keeps the opening and the closing together, and the next person cannot forget the second.
