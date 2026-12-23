# Patrones de resolución de problemas: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../problem-solving-and-live-coding/07-problem-solving-patterns/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [patterns_practice.py](patterns_practice.py).

```python
from itertools import combinations


def count_labels(labels: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return counts


def has_pair(values: list[int], target: int) -> bool:
    left, right = 0, len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return True
        if total < target:
            left += 1
        else:
            right -= 1
    return False


def best_window(values: list[int], size: int) -> int:
    if type(size) is not int:
        raise TypeError("size must be an integer")
    if not 1 <= size <= len(values):
        raise ValueError("size must be from 1 to the length of the list")
    current = 0
    for index in range(size):
        current += values[index]
    best = current
    for index in range(size, len(values)):
        current += values[index] - values[index - size]
        best = max(best, current)
    return best


def has_pair_slow(values: list[int], target: int) -> bool:
    return any(left + right == target for left, right in combinations(values, 2))


def best_window_slow(values: list[int], size: int) -> int:
    return max(sum(values[start : start + size]) for start in range(len(values) - size + 1))


print(count_labels(["a", "b", "a"]), count_labels([]))

for values, target in (([1, 3, 6, 8], 9), ([1, 3, 6, 8], 5), ([4, 4], 8), ([4], 8)):
    result = has_pair(values, target)
    assert result == has_pair_slow(values, target)
    print(values, target, result)

for values, size in (([4, -1, 3, 2], 2), ([-5, -2, -9], 2), ([4, -1, 3, 2], 4)):
    result = best_window(values, size)
    assert result == best_window_slow(values, size)
    print(values, size, result)
```

### Salida

```text
{'a': 2, 'b': 1} {}
[1, 3, 6, 8] 9 True
[1, 3, 6, 8] 5 False
[4, 4] 8 True
[4] 8 False
[4, -1, 3, 2] 2 5
[-5, -2, -9] 2 -7
[4, -1, 3, 2] 4 8
```

## Trazas

- **Mapa de frecuencia:** `{}` → `{"a": 1}` → `{"a": 1, "b": 1}` → `{"a": 2, "b": 1}`.
- **Dos punteros, objetivo 9:** 1 + 8 es 9, así que termina en el primer paso. Con el objetivo 5: 1 + 8 y 1 + 6 se pasan, 1 + 3 no llega, y los punteros se encuentran.
- **Ventana de 2 en `[4, -1, 3, 2]`:** 3, después 3 - 4 + 3 = 2, después 2 + 1 + 2 = 5.

## Por qué funciona

- `[4, 4]` tiene un par porque hay dos posiciones. `[4]` no, porque `left < right` nunca permite la misma posición dos veces.
- Solo con números negativos, la mejor suma es -7. Si `best` empezara en cero, la respuesta sería una ventana que no existe.
- Las versiones lentas siguen la definición directamente, así que es fácil ver que son correctas. Comparar las dos con muchas entradas pequeñas encuentra errores de la versión rápida. Solo después de esa comparación merece la pena ganar velocidad.
