# Organizar Código con Imports, Módulos y Paquetes: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../errors-files-and-modules/05-imports-modules-and-packages/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [run_study_app.py](run_study_app.py).

```python
from study_app.formatting import format_result
from study_app.grading import classify_score


def main() -> None:
    results = {"imports": 91, "packages": 80, "relative imports": 67}
    for topic, score in results.items():
        print(format_result(topic, classify_score(score)))


if __name__ == "__main__":
    main()
```

### Salida · run_study_app.py

```text
imports: ready
packages: ready
relative imports: review
```

Archivo: [study_app/__init__.py](study_app/__init__.py).

```python
"""Fictional study application."""
```

Archivo: [study_app/grading.py](study_app/grading.py).

```python
READY_SCORE = 80


def classify_score(score: int) -> str:
    if score >= READY_SCORE:
        return "ready"
    return "review"
```

Archivo: [study_app/formatting.py](study_app/formatting.py).

```python
def format_result(topic: str, status: str) -> str:
    return f"{topic}: {status}"
```

## Por qué funciona

- Ejecuta `python run_study_app.py` dentro de la carpeta que lo contiene. Python añade esa carpeta a la ruta de importación, así que encuentra `study_app` sin cambios en `sys.path`.
- Cada módulo tiene una responsabilidad. La regla de la nota puede cambiar sin tocar el formato del texto.

## Respuestas

1. Solo `study_app`. Llegas a la función con `study_app.grading.classify_score`.
2. Solo se crea `classify_score` en el espacio de nombres local. `study_app` se carga, pero el nombre no está disponible allí.
3. Primero `study_app/__init__.py`, después `study_app/grading.py`, de arriba abajo. Una segunda importación usa los módulos guardados en `sys.modules`.
4. El texto `"__main__"`.
5. Ejecutado por su ruta, el archivo es `__main__` y no conoce su paquete, así que `from .grading import ...` lanza `ImportError`.
6. Cuando ejecutas un módulo que pertenece a un paquete y usa importaciones relativas, o una herramienta del entorno, como `python -m pip`.
7. Su existencia marca la carpeta como un paquete regular. El código dentro es opcional.
