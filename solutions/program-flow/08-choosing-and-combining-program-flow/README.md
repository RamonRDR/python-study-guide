# Choosing and Combining Program Flow: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../program-flow/08-choosing-and-combining-program-flow/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [event_flow.py](event_flow.py).

```python
events = ["ready", "skip", "running", "done", "running"]

for position, event in enumerate(events, start=1):
    if event == "skip":
        continue

    match event:
        case "ready" | "running":
            print(f"{position}: {event}")
        case "done":
            print(f"Done at position {position}")
            break
        case _:
            print(f"{position}: unknown event {event}")
else:
    print("No done event")
```

### Output

```text
1: ready
3: running
Done at position 4
```

## The responsibility of each tool

`for` visits the events, `enumerate()` gives the positions, `continue` ignores an event, `match` chooses the action, `break` stops at the first `"done"`, and `else` reports that there was none.

## Answers

1. The number of events is already known. `for` advances by itself; `while` needs an index and can loop forever if you forget to change it.
2. It gives the position and the event together. With `range(len(events))`, you must also write `events[index]` and add 1.
3. It ends that iteration before the `match`. The position still counts, so `running` has the number 3.
4. The `else` runs only when the loop reaches its natural end, and `break` avoids that end.
5. There is one value, compared with a small group of fixed options, and two of them share the same action.
6. Yes. `if event in ("ready", "running")`, `elif event == "done"` and `else` give the same output.
7. There is no single answer. A good one names a reason, for example: the `if` version uses fewer new ideas, and the `match` version shows all the states in one place.
