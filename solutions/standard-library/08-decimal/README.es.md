# Diseñando Contratos de Precisión y Redondeo Decimal: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../standard-library/08-decimal/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [measurement_price.py](measurement_price.py).

```python
from dataclasses import dataclass
from decimal import (
    ROUND_HALF_UP,
    Context,
    Decimal,
    DecimalException,
    Inexact,
    Rounded,
    getcontext,
    localcontext,
)

CENT = Decimal("0.01")


@dataclass(frozen=True)
class Price:
    amount: Decimal
    inexact: bool
    rounded: bool


def read_number(text: str) -> Decimal:
    try:
        number = Decimal(text)
    except DecimalException as error:
        raise ValueError(f"not a decimal number: {text!r}") from error
    if not number.is_finite():
        raise ValueError(f"not a finite number: {text!r}")
    return number


def read_unit_price(text: str) -> Decimal:
    number = read_number(text)
    with localcontext(prec=28) as context:
        context.traps[Inexact] = True
        try:
            return number.quantize(CENT)
        except DecimalException as error:
            raise ValueError(f"not a price with two decimal places: {text!r}") from error


def calculate_price(
    unit_price: str, quantity: str, adjustment: str, context: Context | None = None
) -> Price:
    price = read_unit_price(unit_price)
    amount, rate = read_number(quantity), read_number(adjustment)

    chosen = context or Context(prec=28, rounding=ROUND_HALF_UP)
    if chosen.prec < 20:
        raise ValueError("the context needs at least 20 digits")
    with localcontext(chosen) as active:
        active.clear_flags()
        total = price * amount * (1 + rate)
        inexact, rounded = active.flags[Inexact], active.flags[Rounded]
        return Price(total.quantize(CENT, rounding=ROUND_HALF_UP), inexact, rounded)


def main() -> None:
    precision_before = getcontext().prec
    cases = [
        ("19.90", "3", "0.075"),
        ("0.10", "1.25", "0"),
        ("19.90", "0.3333333333333333333333333333", "0.075"),
        ("1.500", "2", "0"),
        ("1.505", "2", "0"),
        ("NaN", "2", "0"),
    ]
    for case in cases:
        try:
            result = calculate_price(*case)
        except ValueError as error:
            print("Rejected:", error)
        else:
            print(f"{result.amount} (inexact: {result.inexact}, rounded: {result.rounded})")

    assert calculate_price("0.10", "1.25", "0").amount == Decimal("0.13")
    print("Context unchanged:", getcontext().prec == precision_before)


if __name__ == "__main__":
    main()
```

### Salida

```text
64.18 (inexact: False, rounded: False)
0.13 (inexact: False, rounded: False)
7.13 (inexact: True, rounded: True)
3.00 (inexact: False, rounded: False)
Rejected: not a price with two decimal places: '1.505'
Rejected: not a finite number: 'NaN'
Context unchanged: True
```

## Retos de extensión

- **Valores no finitos:** `read_number()` rechaza `NaN` e infinitos.
- **Punto medio:** 0.10 × 1.25 es exactamente 0.125. `ROUND_HALF_UP` da 0.13, y `ROUND_HALF_EVEN` daría 0.12. El `assert` protege la elección.
- **Contexto explícito:** el último parámetro acepta uno, y se rechaza una precisión menor que 20.
- **Representación externa:** envía el importe como texto con dos decimales, `str(result.amount)`, e indica la moneda en otro campo. Un número JSON puede convertirse en `float` al otro lado.

## Por qué funciona

- Los valores vienen de texto, así que `Decimal` recibe exactamente lo que la persona escribió. `Decimal(19.9)` recibiría la aproximación binaria.
- `1.500` se acepta porque solo se pierde un cero. `1.505` pierde información, así que el `Inexact` capturado se convierte en un error.
- Las flags se leen antes del último `quantize()`. Describen el cálculo, no el redondeo final: solo el tercer caso necesitó más de 28 dígitos.
- `localcontext()` trabaja sobre una copia, y la última línea confirma que la precisión original sigue ahí.
