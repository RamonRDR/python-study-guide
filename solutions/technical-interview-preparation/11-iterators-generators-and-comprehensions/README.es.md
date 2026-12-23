# Iteradores, generadores y comprensiones: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/11-iterators-generators-and-comprehensions/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [recorded_stream.py](recorded_stream.py).

```python
from collections.abc import Iterable, Iterator


def recorded(values: Iterable[int], consumed: list[int]) -> Iterator[int]:
    for value in values:
        consumed.append(value)
        yield value


def eligible_rows(rows: Iterable[int], minimum: int) -> Iterator[int]:
    for row in rows:
        if row >= minimum:
            yield row


consumed: list[int] = []
stream = eligible_rows(recorded([0, 3, 1, 4], consumed), 3)
print("Before next:", consumed)
print("First:", next(stream), "consumed:", consumed)
print("Rest:", list(stream), "consumed:", consumed)
print("Exhausted:", list(stream), next(stream, "no more values"))
print("Empty input:", list(eligible_rows([], 3)))
```

### Salida

```text
Before next: []
First: 3 consumed: [0, 3]
Rest: [4] consumed: [0, 3, 1, 4]
Exhausted: [] no more values
Empty input: []
```

## Por qué funciona

- Crear el generador no consume nada. El primer `next()` lee 0, lo descarta, lee 3 y se detiene allí.
- Un generador agotado sigue agotado. Para recorrer los datos otra vez, crea otro generador a partir de la fuente.

## Respuestas

1. En un flujo grande, `[row for row in rows if row >= 3]` lee todo y guarda todos los resultados antes de que recibas el primero. El generador entrega el primero en cuanto lo encuentra y mantiene una fila cada vez.
2. Una lista se justifica cuando necesitas la longitud, un índice, recorrer los datos más de una vez u ordenar, y cuando la fuente se cerrará antes del uso.
