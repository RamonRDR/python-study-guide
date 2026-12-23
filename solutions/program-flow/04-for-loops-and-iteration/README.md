# `for` Loops and Iteration: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../program-flow/04-for-loops-and-iteration/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [long_sessions.py](long_sessions.py).

```python
study_minutes = [25, 40, 15, 50]
long_sessions = []

for minutes in study_minutes:
    if minutes >= 30:
        long_sessions.append(minutes)

print(long_sessions)
print(len(long_sessions))
```

### Output · long_sessions.py

```text
[40, 50]
2
```

File: [course_loop.py](course_loop.py).

```python
course = {
    "title": "Python",
    "phase": 4,
    "chapter": 4,
}

for key in course:
    print(key)

for key, value in course.items():
    print(key, value)
```

### Output · course_loop.py

```text
title
phase
chapter
title Python
phase 4
chapter 4
```

## Answers

1. The iterable is the list `study_minutes`.
2. The loop target is `minutes`, which receives one item in each iteration.
3. Four, one for each item.
4. The body starts four times, but the condition is true only for 40 and 50. For 25 and 15, Python skips the `append()`.
