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
