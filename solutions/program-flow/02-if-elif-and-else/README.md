# `if`, `elif`, and `else`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../program-flow/02-if-elif-and-else/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_decision.py](study_decision.py).

```python
minutes = 42
completed = True
has_notes = False

if completed:
    print("Session completed")

if has_notes:
    print("Notes available")

if minutes >= 60:
    duration = "Long"
elif minutes >= 30:
    duration = "Medium"
else:
    duration = "Short"

print("Duration:", duration)
```

### Output

```text
Session completed
Duration: Medium
```

## Other starting values

- With `minutes = 60`, `completed = False` and `has_notes = True`, the output is `Notes available` and `Duration: Long`.
- With `minutes = 29`, `completed = False` and `has_notes = False`, the output is only `Duration: Short`.

## Why it works

- The first two decisions are independent, so each one has its own `if`. With `elif`, the notes would never appear in a completed session.
- The duration has only one answer, so it uses one chain. Python stops at the first true condition, and for this reason 60 comes before 30.
- The `else` guarantees that `duration` always exists for the last line.
