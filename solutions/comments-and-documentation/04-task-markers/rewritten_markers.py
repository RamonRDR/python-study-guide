def parse_code(raw_code: str) -> str:
    """Return a fictional product code without surrounding spaces."""
    # TODO(#128): Accept codes separated by semicolons after the import format
    # is approved. Remove this marker when the format test covers semicolons.

    # FIXME(#241): Codes such as "0042" lose their leading zeroes in the export.
    # Remove this marker when the export keeps the code as text.
    return raw_code.strip()


# NOTE: Rates are fractions: 0.15 means 15 percent.
SERVICE_RATE = 0.15


def calculate_service_fee(amount: float) -> float:
    """Return the fictional service fee for an amount."""
    # HACK(#305): The fictional provider sends negative amounts for refunds.
    # Remove abs() when the provider sends a separate refund field.
    return abs(amount) * SERVICE_RATE


print(parse_code(" 0042 "))
print(calculate_service_fee(-200.0))
