# `range()`, `enumerate()` y `zip()`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../program-flow/05-range-enumerate-and-zip/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_schedule.py](study_schedule.py).

```python
topics = ["strings", "collections", "flow"]
minutes = [20, 35, 30]

for number, (topic, duration) in enumerate(zip(topics, minutes, strict=True), start=1):
    print(f"{number}. {topic} - {duration} min")

for remaining in range(3, 0, -1):
    print(remaining)
print("Start")
```

### Salida

```text
1. strings - 20 min
2. collections - 35 min
3. flow - 30 min
3
2
1
Start
```

## Por qué funciona

- `zip()` crea pares y `enumerate()` añade un número a cada par, así que el objetivo tiene la forma `number, (topic, duration)`. Los paréntesis son necesarios.
- Con `strict=True`, las listas de longitudes diferentes lanzan `ValueError`. Sin él, el elemento sobrante desaparecería sin aviso.
- `range(3, 0, -1)` se detiene antes de 0. `Start` está fuera del bucle, así que aparece una vez.
