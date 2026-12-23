# Sets and Unique Values: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../collections/05-sets-and-unique-values/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [skill_groups.py](skill_groups.py).

```python
backend = {"python", "sql", "git"}
automation = {"python", "testing", "git"}

print("Backend count:", len(backend))
print("Automation count:", len(automation))
print("Python in backend:", "python" in backend)
print("Python in automation:", "python" in automation)

shared = backend & automation
backend_only = backend - automation
automation_only = automation - backend
combined = backend | automation
exclusive = backend ^ automation

print("Shared correct:", shared == {"python", "git"})
print("Backend-only correct:", backend_only == {"sql"})
print("Automation-only correct:", automation_only == {"testing"})
print("Exclusive correct:", exclusive == {"sql", "testing"})
print("Combined count:", len(combined))

backend.add("apis")
automation.discard("testing")
print("APIs in backend:", "apis" in backend)
print("Testing in automation:", "testing" in automation)

backend_copy = backend.copy()
backend_copy.add("linux")
print("Linux in original:", "linux" in backend)
print("Linux in copy:", "linux" in backend_copy)
```

### Output

```text
Backend count: 3
Automation count: 3
Python in backend: True
Python in automation: True
Shared correct: True
Backend-only correct: True
Automation-only correct: True
Exclusive correct: True
Combined count: 4
APIs in backend: True
Testing in automation: False
Linux in original: False
Linux in copy: True
```

## Why it works

- The program compares sets in place of printing them, because a set has no guaranteed order.
- The difference depends on the side: `backend - automation` is not `automation - backend`. The other three operations give the same result in both directions.
- The results were created before `add()` and `discard()`, so they do not change later.
- `discard()` does nothing when the element is absent. `remove()` would raise `KeyError`.
