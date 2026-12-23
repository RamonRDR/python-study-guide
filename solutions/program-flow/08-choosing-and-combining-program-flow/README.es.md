# Elegir y Combinar el Flujo del Programa: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../program-flow/08-choosing-and-combining-program-flow/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [event_flow.py](event_flow.py).

```python
events = ["ready", "skip", "running", "done", "running"]

for position, event in enumerate(events, start=1):
    if event == "skip":
        continue

    match event:
        case "ready" | "running":
            print(f"{position}: {event}")
        case "done":
            print(f"Done at position {position}")
            break
        case _:
            print(f"{position}: unknown event {event}")
else:
    print("No done event")
```

### Salida

```text
1: ready
3: running
Done at position 4
```

## La responsabilidad de cada herramienta

`for` recorre los eventos, `enumerate()` da las posiciones, `continue` ignora un evento, `match` elige la acción, `break` se detiene en el primer `"done"`, y `else` informa de que no hubo ninguno.

## Respuestas

1. La cantidad de eventos ya se conoce. `for` avanza solo; `while` necesita un índice y puede repetirse para siempre si olvidas cambiarlo.
2. Da la posición y el evento juntos. Con `range(len(events))`, también hay que escribir `events[index]` y sumar 1.
3. Termina esa iteración antes del `match`. La posición sigue contando, así que `running` tiene el número 3.
4. El `else` solo se ejecuta cuando el bucle llega a su final natural, y `break` evita ese final.
5. Hay un solo valor, comparado con un pequeño grupo de opciones fijas, y dos de ellas comparten la misma acción.
6. Sí. `if event in ("ready", "running")`, `elif event == "done"` y `else` dan la misma salida.
7. No hay una respuesta única. Una buena respuesta da un motivo, por ejemplo: la versión con `if` usa menos ideas nuevas, y la versión con `match` muestra todos los estados en un lugar.
