# Funciones Numéricas Incorporadas: `round()`, `abs()`, `min()`, `max()` y `sum()`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../strings-and-numbers/04-numeric-builtins/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [numeric_report.py](numeric_report.py).

```python
measurements = [12.5, -3.2, 8.75, 4.0]

minimum = min(measurements)
maximum = max(measurements)
total = sum(measurements)

print("Minimum:", minimum)
print("Maximum:", maximum)
print("Total:", total)
print("Minimum magnitude:", abs(minimum))
print("Rounded total:", round(total, 1))
print("Range width:", maximum - minimum)

empty_measurements = []
print("Empty minimum:", min(empty_measurements, default=None))
print("Empty maximum:", max(empty_measurements, default=None))
```

### Salida

```text
Minimum: -3.2
Maximum: 12.5
Total: 22.05
Minimum magnitude: 3.2
Rounded total: 22.1
Range width: 15.7
Empty minimum: None
Empty maximum: None
```

## Por qué funciona

- El mínimo y el máximo se guardan porque el programa usa cada uno dos veces.
- `abs()` quita el signo: da la distancia a cero.
- En el ejercicio adicional, `None` dice "no hay mediciones". El valor `0` sería incorrecto aquí, porque cero es una medición posible y nadie vería la diferencia.
- Para una lista de precios a sumar, `0` tiene sentido, y `sum([])` ya lo devuelve.
