# Algoritmos de búsqueda: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../problem-solving-and-live-coding/05-searching-algorithms/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [searches.py](searches.py).

```python
def linear_search(values: list[int], target: int) -> int:
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values: list[int], target: int, trace: list[str] | None = None) -> int:
    left, right = 0, len(values)
    while left < right:
        if trace is not None:
            trace.append(f"[{left},{right})")
        middle = (left + right) // 2
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle
    if trace is not None:
        trace.append(f"[{left},{right})")
    if left < len(values) and values[left] == target:
        return left
    return -1


values = [2, 4, 4, 7, 9]
for target in (1, 10, 4):
    trace: list[str] = []
    print(target, binary_search(values, target, trace), " ".join(trace))

for values, target in (([], 5), ([5], 5), ([5], 4), ([3, 3, 3], 3)):
    print(values, target, linear_search(values, target), binary_search(values, target))

unsorted = [9, 2, 7]
print(unsorted, 9, linear_search(unsorted, 9), binary_search(unsorted, 9))
```

### Salida

```text
1 -1 [0,5) [0,2) [0,1) [0,0)
10 -1 [0,5) [3,5) [5,5)
4 1 [0,5) [0,2) [0,1) [1,1)
[] 5 -1 -1
[5] 5 0 0
[5] 4 -1 -1
[3, 3, 3] 3 0 0
[9, 2, 7] 9 0 -1
```

## Por qué funciona

- El objetivo 1 siempre mueve el límite derecho hasta `[0,0)`: la posición 0 existe, pero guarda 2, así que la respuesta es -1. El objetivo 10 siempre mueve el límite izquierdo hasta `[5,5)`: la posición 5 no existe, y `left < len(values)` impide el acceso.
- Con valores iguales, las dos funciones devuelven la primera posición, porque la búsqueda binaria continúa hacia la izquierda cuando encuentra el objetivo.
- La última línea muestra la lista desordenada: 9 está allí, y la búsqueda binaria dice -1. Descarta la mitad de la lista porque el orden garantiza que el objetivo no puede estar en ella. Sin el orden, no hay garantía, así que cualquier respuesta está fuera del contrato, aunque acierte por casualidad.
