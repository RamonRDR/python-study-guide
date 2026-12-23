# Bucles `while` y Repetición Guiada por Estado: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../program-flow/06-while-loops-and-state-driven-repetition/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [progress_tracker.py](progress_tracker.py).

```python
completed = 0
target = 4

while completed < target:
    completed += 1
    print("Completed:", completed)

print("Target reached")
```

### Salida

```text
Completed: 1
Completed: 2
Completed: 3
Completed: 4
Target reached
```

## Respuestas

1. `completed` es `0` y `target` es `4`.
2. `completed < target`.
3. `completed += 1`. Sin ella, la condición sería verdadera para siempre.
4. `completed` igual a `4`, porque `4 < 4` es falso.
5. No. Python evalúa la condición antes de la primera iteración, ve que es falsa e imprime solo `Target reached`.
