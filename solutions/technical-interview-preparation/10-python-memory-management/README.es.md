# Gestión de memoria en Python: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/10-python-memory-management/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [cache_practice.py](cache_practice.py).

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

### Salida

```text
After the update of a: {'a': 10, 'c': 3}
Cache: {} | external name: ['a large page']
Reachable cycle is alive: True
Unreachable cycle is alive: False
```

## Por qué funciona

- Actualizar `a` mueve la clave al final, así que `b` pasa a ser la entrada más antigua y sale cuando llega `c`.
- `clear()` elimina las referencias de la caché. El nombre `page` todavía se refiere a la lista, así que esta sigue en la memoria. Una caché no puede liberar lo que otra parte del programa todavía usa.
- **El ciclo:** `left → right → left`. Mientras un nombre lleva a uno de ellos, los dos son alcanzables, y esto es retención, no un defecto del recolector. Después de `del`, ningún nombre lleva allí. Las referencias entre ellos siguen, y en CPython el recolector de basura encuentra el grupo y lo libera.
- `gc.collect()` es solo para la demostración. Un programa no debe depender de cuándo ocurre la recolección.
