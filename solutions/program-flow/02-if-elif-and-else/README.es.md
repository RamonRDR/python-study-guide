# `if`, `elif` y `else`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../program-flow/02-if-elif-and-else/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_decision.py](study_decision.py).

```python
minutes = 42
completed = True
has_notes = False

if completed:
    print("Session completed")

if has_notes:
    print("Notes available")

if minutes >= 60:
    duration = "Long"
elif minutes >= 30:
    duration = "Medium"
else:
    duration = "Short"

print("Duration:", duration)
```

### Salida

```text
Session completed
Duration: Medium
```

## Otros valores iniciales

- Con `minutes = 60`, `completed = False` y `has_notes = True`, la salida es `Notes available` y `Duration: Long`.
- Con `minutes = 29`, `completed = False` y `has_notes = False`, la salida es solo `Duration: Short`.

## Por qué funciona

- Las dos primeras decisiones son independientes, así que cada una tiene su propio `if`. Con `elif`, las notas nunca aparecerían en una sesión completada.
- La duración tiene una sola respuesta, así que usa una cadena. Python se detiene en la primera condición verdadera, y por eso 60 va antes de 30.
- El `else` garantiza que `duration` siempre exista en la última línea.
