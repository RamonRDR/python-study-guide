# Encapsulación, abstracción y SOLID: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/08-encapsulation-abstraction-and-solid/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [stock_checks.py](stock_checks.py).

```python
from abc import ABC, abstractmethod


class Stock:
    def __init__(self, quantity: int) -> None:
        self._quantity = quantity

    @property
    def quantity(self) -> int:
        return self._quantity

    def remove(self, amount: int) -> None:
        if not 0 <= amount <= self._quantity:
            raise ValueError("invalid amount")
        self._quantity -= amount


class StockReader(ABC):
    @abstractmethod
    def available(self) -> int:
        """Return available quantity."""


def remaining(reader: StockReader) -> int:
    return reader.available()


class FakeReader(StockReader):
    def available(self) -> int:
        return 7


print("Fake reader:", remaining(FakeReader()))

stock = Stock(3)
try:
    stock.remove(4)
except ValueError as error:
    print("Rejected:", error)
print("Still in stock:", stock.quantity)
```

### Salida

```text
Fake reader: 7
Rejected: invalid amount
Still in stock: 3
```

## Por qué funciona

- El código es una versión más corta del ejemplo de la lección, sin las comprobaciones de tipo. `remaining()` no cambió: solo necesita un objeto con `available()`.
- `remove()` comprueba antes de restar. Si restara primero, el error dejaría las existencias en -1.

## Respuestas

1. **Inversión de dependencias:** `remaining()` depende de la abstracción `StockReader`, y no de dónde se guardan las existencias.
2. **Sustitución de Liskov:** el falso sustituye al lector real porque cumple la promesa de devolver un entero.
3. **Un coste:** hay una clase más que leer y mantener, y para encontrar el comportamiento real hay que descubrir qué lector se usa. Con un solo lector y sin plan de otro, una llamada directa es más simple.
