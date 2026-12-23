# Software Engineering and Technical Decisions: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/21-software-engineering-and-technical-decisions/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [report_checks.py](report_checks.py).

```python
from collections.abc import Callable, Iterable


def progress_report(learner: str, load_completed: Callable[[str], Iterable[int]]) -> dict[str, int]:
    if not isinstance(learner, str) or not learner.strip():
        raise ValueError("learner must be nonblank text")
    completed = set()
    for lesson_id in load_completed(learner):
        if type(lesson_id) is not int or lesson_id < 1:
            raise ValueError("invalid lesson identifier")
        completed.add(lesson_id)
    return {"completed": len(completed)}


def unavailable_storage(learner: str) -> list[int]:
    raise ConnectionError("storage is unavailable")


print("Repeated lessons:", progress_report("learner-a", lambda learner: [1, 2, 2]))
print("No lessons:", progress_report("learner-a", lambda learner: []))
for name, learner, loader in (
    ("invalid ID", "learner-a", lambda learner: [0]),
    ("blank learner", " ", lambda learner: [1]),
    ("storage failure", "learner-a", unavailable_storage),
):
    try:
        progress_report(learner, loader)
    except (ValueError, ConnectionError) as error:
        print(f"{name}: {type(error).__name__}, {error}")
```

### Output

```text
Repeated lessons: {'completed': 2}
No lessons: {'completed': 0}
invalid ID: ValueError, invalid lesson identifier
blank learner: ValueError, learner must be nonblank text
storage failure: ConnectionError, storage is unavailable
```

## Acceptance cases

- Lessons 1, 2 and 2 give 2 completed lessons, and an empty history gives 0.
- An ID below 1 or a blank learner raises `ValueError`.
- A storage failure reaches the caller. The report never shows 0 in its place.

## A short ADR

- **Context:** the rule must be tested without a database, and the storage may change.
- **Decision:** the function receives the loader as an argument.
- **Alternative:** query the database inside the rule. It has fewer parts, but each test needs a database, and a failure of the query mixes with a failure of the rule.
- **Consequence:** the caller must connect the parts, and the real query needs its own integration test.

## Measurement and rollback

- **Trade-off and measurement:** counting in Python loads every ID, and `COUNT(DISTINCT ...)` would load one number. Measure the time and the rows of the real history before you change it.
- **Rollback:** the report only reads, so returning to the previous version is enough. If the change included a migration, keep the old column until the new version is confirmed.
