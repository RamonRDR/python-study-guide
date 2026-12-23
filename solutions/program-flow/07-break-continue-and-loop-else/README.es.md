# `break`, `continue` y `else` de Bucles: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../program-flow/07-break-continue-and-loop-else/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [task_codes.py](task_codes.py).

```python
task_codes = ["A10", "B20", "SKIP", "C30", "STOP", "D40"]

for task_code in task_codes:
    if task_code == "SKIP":
        continue
    if task_code == "STOP":
        break
    print(task_code)
else:
    print("All tasks processed")
```

### Salida

```text
A10
B20
C30
```

## Sin STOP

El bucle llega al final de la lista, así que `D40` también aparece, y el `else` imprime `All tasks processed` después. `SKIP` sigue sin aparecer.

## Por qué funciona

- `continue` abandona solo la iteración actual. `break` abandona todo el bucle, así que `D40` nunca se lee.
- El `else` tiene la misma sangría que `for`. Significa "no ocurrió ningún `break`", no "el último `if` fue falso".
