# Bucles `for` e Iteración: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../program-flow/04-for-loops-and-iteration/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [long_sessions.py](long_sessions.py).

```python
study_minutes = [25, 40, 15, 50]
long_sessions = []

for minutes in study_minutes:
    if minutes >= 30:
        long_sessions.append(minutes)

print(long_sessions)
print(len(long_sessions))
```

### Salida · long_sessions.py

```text
[40, 50]
2
```

Archivo: [course_loop.py](course_loop.py).

```python
course = {
    "title": "Python",
    "phase": 4,
    "chapter": 4,
}

for key in course:
    print(key)

for key, value in course.items():
    print(key, value)
```

### Salida · course_loop.py

```text
title
phase
chapter
title Python
phase 4
chapter 4
```

## Respuestas

1. El iterable es la lista `study_minutes`.
2. El objetivo del bucle es `minutes`, que recibe un elemento en cada iteración.
3. Cuatro, una por cada elemento.
4. El cuerpo empieza cuatro veces, pero la condición solo es verdadera para 40 y 50. Para 25 y 15, Python omite el `append()`.
