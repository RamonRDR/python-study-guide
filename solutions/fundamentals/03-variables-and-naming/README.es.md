# Variables y Nombres: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../fundamentals/03-variables-and-naming/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_session.py](study_session.py).

```python
GUIDE_NAME = "Python Study Guide"

learner_name = input("What is your name? ")
study_topic = input("Which topic will you study? ")
practice_minutes = input("How many minutes will you practice? ")

print()
print("Guide:", GUIDE_NAME)
print("Learner:", learner_name)
print("Topic:", study_topic)
print("Minutes:", practice_minutes)

study_topic = "Review completed"
print("Updated topic:", study_topic)
```

### Ejemplo de ejecución

El texto después de cada pregunta lo escribió el usuario.

```text
What is your name? Maya
Which topic will you study? Variables
How many minutes will you practice? 45

Guide: Python Study Guide
Learner: Maya
Topic: Variables
Minutes: 45
Updated topic: Review completed
```

## Por qué funciona

- `GUIDE_NAME` usa mayúsculas porque el programa no pretende cambiarlo. Es una convención: Python no impide el cambio.
- La segunda asignación a `study_topic` hace que el nombre se refiera a un valor nuevo. El primer `print()` ya se ejecutó, así que su línea no cambia.
- Con `x` en lugar de `study_topic`, el programa sigue funcionando, pero quien lee tiene que buscar la asignación para descubrir qué significa `x`. Un buen nombre ayuda a las personas, no a Python.
