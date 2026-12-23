# Concurrencia, paralelismo y GIL: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/14-concurrency-parallelism-and-the-gil/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [counter_checks.py](counter_checks.py).

```python
from concurrent.futures import ThreadPoolExecutor
from threading import Lock


def count_updates(workers: int, updates: int) -> int:
    if type(workers) is not int or workers < 1:
        raise ValueError("workers must be a positive integer")
    if type(updates) is not int or updates < 0:
        raise ValueError("updates must be a nonnegative integer")

    count = 0
    lock = Lock()

    def increment_many() -> None:
        nonlocal count
        for _ in range(updates):
            with lock:
                count += 1

    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(increment_many) for _ in range(workers)]
        for future in futures:
            future.result()
    return count


print("4 x 250:", count_updates(4, 250))
print("4 x 0:", count_updates(4, 0))
for workers, updates in ((0, 1), (1, -1), (2.0, 1), (1, True)):
    try:
        count_updates(workers, updates)
    except ValueError as error:
        print((workers, updates), "rejected:", error)
```

### Salida

```text
4 x 250: 1000
4 x 0: 0
(0, 1) rejected: workers must be a positive integer
(1, -1) rejected: updates must be a nonnegative integer
(2.0, 1) rejected: workers must be a positive integer
(1, True) rejected: updates must be a nonnegative integer
```

## Por qué funciona

- `future.result()` espera a cada trabajador y lanza su excepción, si la hay. Sin él, un fallo en un hilo podría pasar desapercibido.

## Respuestas

1. `count += 1` lee, suma y escribe. Sin un bloqueo, dos hilos pueden leer el mismo valor, y se pierde una actualización. Esto depende de cuándo el sistema cambia de un hilo a otro, así que cien ejecuciones correctas solo dicen que el mal momento aún no ocurrió.
2. El bloqueo permite que solo un hilo actualice cada vez, así que aquí no hay ganancia de velocidad, y está el coste del bloqueo. El ejemplo muestra un total correcto. Para hablar de velocidad, mide una tarea real y compárala con una versión sin hilos.
