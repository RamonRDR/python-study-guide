# Restricciones y casos límite: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../problem-solving-and-live-coding/02-constraints-and-edge-cases/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [locker.py](locker.py).

```python
MAXIMUM_WEIGHT = 10


def fits_in_locker(weight: int) -> bool:
    if type(weight) is not int:
        raise TypeError("weight must be an integer")
    if weight < 0:
        raise ValueError("weight cannot be negative")
    return 1 <= weight <= MAXIMUM_WEIGHT


def outcome(weight: object) -> bool | str:
    try:
        return fits_in_locker(weight)
    except (TypeError, ValueError) as error:
        return type(error).__name__


for weight in (-1, 0, 1, 5, 10, 11, 2.5, True, "5"):
    print(repr(weight), outcome(weight))
```

### Salida

```text
-1 ValueError
0 False
1 True
5 True
10 True
11 False
2.5 TypeError
True TypeError
'5' TypeError
```

## Tabla de límites

| Peso | Esperado |
| --- | --- |
| -1 | `ValueError` |
| 0 | `False` |
| 1 | `True` |
| 5 | `True` |
| 10 | `True` |
| 11 | `False` |
| 2.5 | `TypeError` |
| `True` | `TypeError` |
| `"5"` | `TypeError` |

## Por qué funciona

- Esta solución decidió que 0 y 11 son pesos reales que el casillero rechaza, así que devuelven `False`. Un peso negativo no existe, así que es un error. Otra política es aceptable si la escribes antes del código.
- Los pesos 1 y 10 detectan el cambio de `<=` por `<`: devolverían `False`. El peso 5 da `True` con los dos operadores, así que un valor típico solo no revela nada sobre los límites.
