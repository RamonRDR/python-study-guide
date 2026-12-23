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
