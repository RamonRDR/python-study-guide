# Python Memory Management: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/10-python-memory-management/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [cache_practice.py](cache_practice.py).

```python
import gc
import weakref


class BoundedCache:
    def __init__(self, capacity: int) -> None:
        self._capacity = capacity
        self._entries: dict[str, object] = {}

    def put(self, key: str, value: object) -> None:
        self._entries.pop(key, None)
        self._entries[key] = value
        if len(self._entries) > self._capacity:
            del self._entries[next(iter(self._entries))]

    def snapshot(self) -> dict[str, object]:
        return self._entries.copy()

    def clear(self) -> None:
        self._entries.clear()


class Node:
    def __init__(self) -> None:
        self.other: Node | None = None


cache = BoundedCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.put("a", 10)
cache.put("c", 3)
print("After the update of a:", cache.snapshot())

page = ["a large page"]
cache.put("page", page)
cache.clear()
print("Cache:", cache.snapshot(), "| external name:", page)

left, right = Node(), Node()
left.other, right.other = right, left
observer = weakref.ref(left)
print("Reachable cycle is alive:", observer() is not None)
del left, right
gc.collect()
print("Unreachable cycle is alive:", observer() is not None)
```

### Output

```text
After the update of a: {'a': 10, 'c': 3}
Cache: {} | external name: ['a large page']
Reachable cycle is alive: True
Unreachable cycle is alive: False
```

## Why it works

- Updating `a` moves it to the end, so `b` becomes the oldest entry and leaves when `c` arrives.
- `clear()` removes the references of the cache. The name `page` still refers to the list, so the list stays in memory. A cache cannot release what another part of the program still uses.
- **The cycle:** `left → right → left`. While a name leads to one of them, the two are reachable, and this is retention and not a defect of the collector. After `del`, no name leads there. The references between them remain, and in CPython the garbage collector finds the group and releases it.
- `gc.collect()` is only for the demonstration. A program must not depend on when the collection happens.
