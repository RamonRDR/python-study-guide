# Gerenciamento de memória em Python: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/10-python-memory-management/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [cache_practice.py](cache_practice.py).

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

### Saída

```text
After the update of a: {'a': 10, 'c': 3}
Cache: {} | external name: ['a large page']
Reachable cycle is alive: True
Unreachable cycle is alive: False
```

## Por que funciona

- Atualizar `a` move a chave para o fim, então `b` vira a entrada mais antiga e sai quando `c` chega.
- `clear()` remove as referências do cache. O nome `page` ainda se refere à lista, então ela continua na memória. Um cache não pode liberar o que outra parte do programa ainda usa.
- **O ciclo:** `left → right → left`. Enquanto um nome leva a um deles, os dois são alcançáveis, e isso é retenção, não um defeito do coletor. Depois do `del`, nenhum nome leva até lá. As referências entre eles continuam, e no CPython o coletor de lixo encontra o grupo e o libera.
- `gc.collect()` serve só para a demonstração. Um programa não deve depender de quando a coleta acontece.
