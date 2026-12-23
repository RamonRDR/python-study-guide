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
