# PEP 8 e Legibilidade em Python: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../comments-and-documentation/06-pep8-and-readability/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [discounted_average.py](discounted_average.py).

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

### Saída

```text
20.0
18.0
0
0
```

## Por que funciona

- `if not prices` substitui as duas verificações: tanto `None` quanto uma lista vazia são falsos. Retornar cedo elimina o aninhamento.
- A entrada vazia continua devolvendo `0`, como antes. Uma função nova poderia lançar um erro, mas uma refatoração precisa manter o comportamento.
- A anotação de tipo diz `Sequence`, porque a função usa `len()`. Um gerador não tem tamanho e falharia, como no original.
- Uma pequena diferença: `z == True` também aceitava `1`, mas não `"yes"`; `if apply_discount` aceita qualquer valor verdadeiro. A anotação `bool` diz a quem chama o que enviar. Não há outro desvio das regras de estilo.
