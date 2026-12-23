# Encapsulamento, abstração e SOLID: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/08-encapsulation-abstraction-and-solid/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [stock_checks.py](stock_checks.py).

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

### Saída

```text
Fake reader: 7
Rejected: invalid amount
Still in stock: 3
```

## Por que funciona

- O código é uma versão mais curta do exemplo da aula, sem as verificações de tipo. `remaining()` não mudou: só precisa de um objeto com `available()`.
- `remove()` confere antes de subtrair. Se subtraísse primeiro, o erro deixaria o estoque em -1.

## Respostas

1. **Inversão de dependência:** `remaining()` depende da abstração `StockReader`, e não de onde o estoque é guardado.
2. **Substituição de Liskov:** o falso substitui o leitor real porque cumpre a promessa de devolver um inteiro.
3. **Um custo:** há uma classe a mais para ler e manter, e para achar o comportamento real é preciso descobrir qual leitor é usado. Com um só leitor e sem plano de outro, uma chamada direta é mais simples.
