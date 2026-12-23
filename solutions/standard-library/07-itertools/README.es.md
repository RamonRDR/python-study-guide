# Diseñando Pipelines Lazy de Iteradores con `itertools`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../standard-library/07-itertools/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [event_pipeline.py](event_pipeline.py).

```python
from itertools import chain, groupby, islice, pairwise


def classify(previous: int, current: int) -> str:
    if current > previous:
        return "up"
    if current < previous:
        return "down"
    return "same"


pages = [[10, 12, 15], [15, 15, 11], [9, 9], [14, 20]]
measurements = chain.from_iterable(pages)

# list() materializes only eight values here. The rest was not read yet.
preview = list(islice(measurements, 8))
print("Preview:", preview)

# The preview consumed its values, so put them back in front of the rest.
complete = chain(preview, measurements)

changes = (classify(previous, current) for previous, current in pairwise(complete))
for change, run in groupby(changes):
    print(f"{change}: {sum(1 for _ in run)}")
```

### Salida

```text
Preview: [10, 12, 15, 15, 15, 11, 9, 9]
up: 2
same: 2
down: 2
same: 1
up: 2
```

## Por qué funciona

- Diez mediciones tienen nueve diferencias, y las secuencias suman nueve: 2 + 2 + 2 + 1 + 2.
- `groupby()` agrupa solo vecinos. Por eso `up` aparece dos veces, que es lo que necesita un resumen de secuencias consecutivas. Aquí no ordenes antes.
- Extra, consumo: `islice()` consume ocho valores de `measurements`, y `chain`, `pairwise()`, el generador y `groupby()` piden un valor cada vez solo cuando se ejecuta el último `for`. Cada `run` debe consumirse antes del grupo siguiente.
- Extra, materialización: solo `list(islice(...))` guarda valores, y nunca más de ocho. `sum(1 for _ in run)` cuenta sin una lista.
