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
