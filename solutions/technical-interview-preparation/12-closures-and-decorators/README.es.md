# Cierres y decoradores: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/12-closures-and-decorators/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [decorated_calls.py](decorated_calls.py).

```python
from functools import wraps


def make_counter():
    count = 0

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


def record_calls(records: list[str]):
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            records.append(function.__name__)
            return function(*args, **kwargs)

        return wrapper

    return decorate


first, second = make_counter(), make_counter()
print("Counters:", first(), first(), second())

calls: list[str] = []


@record_calls(calls)
def divide(total: int, parts: int) -> float:
    """Divide a total into equal parts."""
    return total / parts


print("Positional:", divide(6, 3))
print("Keyword:", divide(total=6, parts=2))
print("Metadata:", divide.__name__, "|", divide.__doc__)
try:
    divide(1, 0)
except ZeroDivisionError as error:
    print("Exception:", error)
print("Calls:", calls)
```

### Salida

```text
Counters: 1 2 1
Positional: 2.0
Keyword: 3.0
Metadata: divide | Divide a total into equal parts.
Exception: division by zero
Calls: ['divide', 'divide', 'divide']
```

## Por qué funciona

- Cada llamada a `make_counter()` crea otro `count`, así que el segundo contador empieza en 1.
- `*args, **kwargs` transmite las dos formas de llamada, y `return` devuelve el resultado. Sin ese `return`, toda función decorada devolvería `None`.
- `wraps()` conserva el nombre y la documentación. Sin él, `divide.__name__` sería `wrapper`.

## Respuestas

1. Si el wrapper capturara la excepción, quien llama recibiría `None` y continuaría con un valor incorrecto, lejos de la causa. Quien escribió `divide()` no pidió ese cambio. Una excepción solo debería desaparecer cuando tratarla es el objetivo declarado del decorador.
