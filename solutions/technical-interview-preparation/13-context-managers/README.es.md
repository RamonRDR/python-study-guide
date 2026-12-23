# Gestores de contexto: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/13-context-managers/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [failed_session.py](failed_session.py).

```python
from contextlib import contextmanager


@contextmanager
def managed_session(events: list[str], can_open: bool = True):
    if not can_open:
        raise ConnectionError("could not open")
    events.append("open")
    try:
        yield events
    finally:
        events.append("close")


def session_with_finally(events: list[str]) -> None:
    events.append("open")
    try:
        events.append("work")
    finally:
        events.append("close")


events: list[str] = []
try:
    with managed_session(events) as session:
        session.append("work")
        raise RuntimeError("failure in the body")
except RuntimeError as error:
    print("Propagated:", error)
print(events, "closed", events.count("close"), "time")

events = []
try:
    with managed_session(events, can_open=False):
        events.append("work")
except ConnectionError as error:
    print("Propagated:", error)
print(events)

events = []
session_with_finally(events)
print(events)
```

### Salida

```text
Propagated: failure in the body
['open', 'work', 'close'] closed 1 time
Propagated: could not open
[]
['open', 'work', 'close']
```

## Por qué funciona

- La excepción entra en el generador en el `yield`. `finally` registra `close` y no captura el error, así que este continúa hacia quien llamó.
- Cuando la entrada falla, el cuerpo no se ejecuta y no se llegó a `finally`, así que no hay `close`. Es correcto: no se abrió nada. Si la entrada adquiere dos recursos y el segundo falla, la propia entrada debe liberar el primero.
- `try`/`finally` tiene el mismo efecto y basta para un solo lugar. El gestor mantiene juntos la apertura y el cierre, y la siguiente persona no puede olvidar el segundo.
