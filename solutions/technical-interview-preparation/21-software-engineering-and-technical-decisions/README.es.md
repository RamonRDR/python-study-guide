# Ingeniería de software y decisiones técnicas: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/21-software-engineering-and-technical-decisions/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [report_checks.py](report_checks.py).

```python
from collections.abc import Callable, Iterable


def progress_report(learner: str, load_completed: Callable[[str], Iterable[int]]) -> dict[str, int]:
    if not isinstance(learner, str) or not learner.strip():
        raise ValueError("learner must be nonblank text")
    completed = set()
    for lesson_id in load_completed(learner):
        if type(lesson_id) is not int or lesson_id < 1:
            raise ValueError("invalid lesson identifier")
        completed.add(lesson_id)
    return {"completed": len(completed)}


def unavailable_storage(learner: str) -> list[int]:
    raise ConnectionError("storage is unavailable")


print("Repeated lessons:", progress_report("learner-a", lambda learner: [1, 2, 2]))
print("No lessons:", progress_report("learner-a", lambda learner: []))
for name, learner, loader in (
    ("invalid ID", "learner-a", lambda learner: [0]),
    ("blank learner", " ", lambda learner: [1]),
    ("storage failure", "learner-a", unavailable_storage),
):
    try:
        progress_report(learner, loader)
    except (ValueError, ConnectionError) as error:
        print(f"{name}: {type(error).__name__}, {error}")
```

### Salida

```text
Repeated lessons: {'completed': 2}
No lessons: {'completed': 0}
invalid ID: ValueError, invalid lesson identifier
blank learner: ValueError, learner must be nonblank text
storage failure: ConnectionError, storage is unavailable
```

## Casos de aceptación

- Las lecciones 1, 2 y 2 dan 2 lecciones completadas, y un historial vacío da 0.
- Un ID menor que 1 o un estudiante en blanco lanza `ValueError`.
- Un fallo del almacenamiento llega a quien llamó. El informe nunca muestra 0 en su lugar.

## Un ADR corto

- **Contexto:** la regla debe probarse sin base de datos, y el almacenamiento puede cambiar.
- **Decisión:** la función recibe el cargador como argumento.
- **Alternativa:** consultar la base de datos dentro de la regla. Tiene menos piezas, pero cada prueba necesita una base de datos, y un fallo de la consulta se mezcla con un fallo de la regla.
- **Consecuencia:** quien llama debe conectar las partes, y la consulta real necesita su propia prueba de integración.

## Medición y vuelta atrás

- **Compromiso y medición:** contar en Python carga todos los ID, y `COUNT(DISTINCT ...)` cargaría un número. Mide el tiempo y las filas del historial real antes de cambiarlo.
- **Vuelta atrás:** el informe solo lee, así que basta con volver a la versión anterior. Si el cambio incluyera una migración, conserva la columna antigua hasta confirmar la nueva versión.
