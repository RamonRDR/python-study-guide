# `*args` and `**kwargs`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../functions/07-args-and-kwargs/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [order_summary.py](order_summary.py).

```python
def summarize_order(order_id, *items, **details):
    print("Order:", order_id)

    for item in items:
        print(item)

    for name, value in details.items():
        print(f"{name}: {value}")


summarize_order("A-104", "notebook", "pen", priority="normal", channel="online")
```

### Output

```text
Order: A-104
notebook
pen
priority: normal
channel: online
```

## Why it works

- The first positional argument goes to `order_id`. The other positional ones go to the tuple `items`.
- The keyword arguments go to the dictionary `details`, in the order of the call.
- With only `summarize_order("A-105")`, the tuple and the dictionary are empty, and the two loops do nothing.
