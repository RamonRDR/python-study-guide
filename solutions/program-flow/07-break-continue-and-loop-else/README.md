# `break`, `continue`, and Loop `else`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../program-flow/07-break-continue-and-loop-else/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [task_codes.py](task_codes.py).

```python
task_codes = ["A10", "B20", "SKIP", "C30", "STOP", "D40"]

for task_code in task_codes:
    if task_code == "SKIP":
        continue
    if task_code == "STOP":
        break
    print(task_code)
else:
    print("All tasks processed")
```

### Output

```text
A10
B20
C30
```

## Without STOP

The loop reaches the end of the list, so `D40` also appears, and the `else` prints `All tasks processed` after it. `SKIP` still does not appear.

## Why it works

- `continue` leaves only the current iteration. `break` leaves the whole loop, so `D40` is never read.
- The `else` has the same indentation as `for`. It means "no `break` happened", not "the last `if` was false".
