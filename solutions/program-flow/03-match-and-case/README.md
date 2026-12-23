# `match` and `case`: Structural Pattern Matching: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../program-flow/03-match-and-case/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [event_match.py](event_match.py).

```python
event = ("move", 3, 8)

match event:
    case ("login", name):
        print("Login:", name)
    case ("logout", name):
        print("Logout:", name)
    case ("move", x, y):
        print("Move:", x, y)
    case _:
        print("Unknown event")

option = 2

match option:
    case 1 | 2 | 3:
        print("Valid option")
    case _:
        print("Invalid option")
```

### Output · event_match.py

```text
Move: 3 8
Valid option
```

File: [request_match.py](request_match.py).

```python
request = {
    "action": "download",
    "file": "guide.pdf",
    "size_mb": 8,
}

match request:
    case {"action": "download", "size_mb": size_mb} if size_mb <= 10:
        print("Small download")
    case {"action": "download"}:
        print("Large download")
    case _:
        print("Other action")
```

### Output · request_match.py

```text
Small download
```

## Other values

- `("login", "Mina")` prints `Login: Mina`, `("logout", "Mina")` prints `Logout: Mina`, and `("unknown",)` prints `Unknown event`.
- With `"size_mb": 25`, the guard is false and the second case prints `Large download`. With `"action": "upload"`, only `_` matches.

## Why it works

- A text such as `"login"` must be equal. A name such as `name` accepts any value and stores it.
- The length also matters: `("move", 3)` does not match the third case.
- A mapping pattern accepts other keys. That is why `"file"` does not need to appear.
- A download without `size_mb` also prints `Large download`. If that is wrong for your program, add a case for the missing size.
