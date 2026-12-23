# Projetando Contratos de Precisão e Arredondamento Decimal: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../standard-library/08-decimal/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [measurement_price.py](measurement_price.py).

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

### Saída

```text
64.18 (inexact: False, rounded: False)
0.13 (inexact: False, rounded: False)
7.13 (inexact: True, rounded: True)
3.00 (inexact: False, rounded: False)
Rejected: not a price with two decimal places: '1.505'
Rejected: not a finite number: 'NaN'
Context unchanged: True
```

## Desafios de extensão

- **Valores não finitos:** `read_number()` rejeita `NaN` e infinitos.
- **Ponto médio:** 0.10 × 1.25 é exatamente 0.125. `ROUND_HALF_UP` dá 0.13, e `ROUND_HALF_EVEN` daria 0.12. O `assert` protege a escolha.
- **Contexto explícito:** o último parâmetro aceita um, e uma precisão abaixo de 20 é rejeitada.
- **Representação externa:** envie o valor como texto com duas casas decimais, `str(result.amount)`, e informe a moeda em outro campo. Um número JSON pode virar `float` do outro lado.

## Por que funciona

- Os valores vêm de texto, então `Decimal` recebe exatamente o que a pessoa escreveu. `Decimal(19.9)` receberia a aproximação binária.
- `1.500` é aceito porque só se perde um zero. `1.505` perde informação, então o `Inexact` capturado vira um erro.
- As flags são lidas antes do último `quantize()`. Elas descrevem o cálculo, não o arredondamento final: só o terceiro caso precisou de mais de 28 dígitos.
- `localcontext()` trabalha em uma cópia, e a última linha confirma que a precisão original continua lá.
