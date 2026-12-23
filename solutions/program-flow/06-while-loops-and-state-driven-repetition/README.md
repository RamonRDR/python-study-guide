# `while` Loops and State-Driven Repetition: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../program-flow/06-while-loops-and-state-driven-repetition/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [progress_tracker.py](progress_tracker.py).

```python
completed = 0
target = 4

while completed < target:
    completed += 1
    print("Completed:", completed)

print("Target reached")
```

### Output

```text
Completed: 1
Completed: 2
Completed: 3
Completed: 4
Target reached
```

## Answers

1. `completed` is `0` and `target` is `4`.
2. `completed < target`.
3. `completed += 1`. Without it, the condition would be true forever.
4. `completed` equal to `4`, because `4 < 4` is false.
5. No. Python evaluates the condition before the first iteration, finds it false, and prints only `Target reached`.
