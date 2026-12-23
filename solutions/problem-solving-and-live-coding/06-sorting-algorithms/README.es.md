# Algoritmos de ordenación: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../problem-solving-and-live-coding/06-sorting-algorithms/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [sorting_traces.py](sorting_traces.py).

```python
from collections import Counter

Trace = list[list[int]]


def bubble_sort(values: list[int]) -> tuple[list[int], Trace]:
    result, trace = values.copy(), []
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        trace.append(result.copy())
        if not swapped:
            break
    return result, trace


def selection_sort(values: list[int]) -> tuple[list[int], Trace]:
    result, trace = values.copy(), []
    for start in range(len(result) - 1):
        smallest = start
        for index in range(start + 1, len(result)):
            if result[index] < result[smallest]:
                smallest = index
        result[start], result[smallest] = result[smallest], result[start]
        trace.append(result.copy())
    return result, trace


def insertion_sort(values: list[int]) -> tuple[list[int], Trace]:
    result, trace = values.copy(), []
    for index in range(1, len(result)):
        saved, gap = result[index], index
        while gap > 0 and result[gap - 1] > saved:
            result[gap] = result[gap - 1]
            gap -= 1
        result[gap] = saved
        trace.append(result.copy())
    return result, trace


def is_correct(source: list[int], result: list[int]) -> bool:
    in_order = all(left <= right for left, right in zip(result, result[1:]))
    return in_order and Counter(result) == Counter(source)


for sort in (bubble_sort, selection_sort, insertion_sort):
    print(sort.__name__, *sort([4, 2, 2, 1])[1])
    for source in ([], [1, 2, 3, 4], [4, 3, 2, 1], [4, 2, 2, 1]):
        before = source.copy()
        result, trace = sort(source)
        assert is_correct(source, result) and source == before
        print(" ", source, "passes:", len(trace))

print("Without the duplicate:", is_correct([4, 2, 2, 1], [1, 2, 4]))
```

### Salida

```text
bubble_sort [2, 2, 1, 4] [2, 1, 2, 4] [1, 2, 2, 4]
  [] passes: 0
  [1, 2, 3, 4] passes: 1
  [4, 3, 2, 1] passes: 3
  [4, 2, 2, 1] passes: 3
selection_sort [1, 2, 2, 4] [1, 2, 2, 4] [1, 2, 2, 4]
  [] passes: 0
  [1, 2, 3, 4] passes: 3
  [4, 3, 2, 1] passes: 3
  [4, 2, 2, 1] passes: 3
insertion_sort [2, 4, 2, 1] [2, 2, 4, 1] [1, 2, 2, 4]
  [] passes: 0
  [1, 2, 3, 4] passes: 3
  [4, 3, 2, 1] passes: 3
  [4, 2, 2, 1] passes: 3
Without the duplicate: False
```

## Por qué funciona

- En la entrada ordenada, bubble necesita una pasada, porque no hubo ningún intercambio. Selection e insertion hacen tres pasadas, pero insertion hace solo una comparación en cada una, y selection siempre examina el resto de la lista.
- `[1, 2, 4]` está en orden ascendente, así que una prueba solo del orden la aceptaría, aunque se perdió un 2. `Counter` compara cuántas veces aparece cada valor. La última línea muestra que la prueba completa la rechaza.
- La copia al principio protege la lista de quien llama, y el `assert` lo confirma.
