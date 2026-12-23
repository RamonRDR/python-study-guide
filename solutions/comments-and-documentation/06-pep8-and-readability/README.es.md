# PEP 8 y Legibilidad en Python: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../comments-and-documentation/06-pep8-and-readability/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [discounted_average.py](discounted_average.py).

```python
from collections.abc import Sequence


def calculate_discounted_average(
    prices: Sequence[float] | None,
    discount_rate: float,
    apply_discount: bool = False,
) -> float:
    """Return the average price, with an optional discount, or 0 without prices."""
    if not prices:
        return 0

    average_price = sum(prices) / len(prices)
    if apply_discount:
        average_price -= average_price * discount_rate

    return average_price


print(calculate_discounted_average([10, 20, 30], 0.1))
print(calculate_discounted_average([10, 20, 30], 0.1, apply_discount=True))
print(calculate_discounted_average([], 0.1))
print(calculate_discounted_average(None, 0.1))
```

### Salida

```text
20.0
18.0
0
0
```

## Por qué funciona

- `if not prices` sustituye las dos comprobaciones: tanto `None` como una lista vacía son falsos. Retornar pronto elimina el anidamiento.
- La entrada vacía sigue devolviendo `0`, como antes. Una función nueva podría lanzar un error, pero una refactorización debe mantener el comportamiento.
- La anotación de tipo dice `Sequence`, porque la función usa `len()`. Un generador no tiene longitud y fallaría, como en el original.
- Una pequeña diferencia: `z == True` también aceptaba `1`, pero no `"yes"`; `if apply_discount` acepta cualquier valor verdadero. La anotación `bool` indica a quien llama qué enviar. No hay otra desviación de las reglas de estilo.
