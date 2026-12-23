# Conversão de Tipos: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../fundamentals/06-type-conversion/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [order_total.py](order_total.py).

```python
quantity = int(input("Quantity: "))
price = float(input("Price: "))

total = quantity * price
print("Total:", total)
```

### Exemplo de execução

O texto depois de cada pergunta foi digitado pelo usuário.

```text
Quantity: 3
Price: 2.5
Total: 7.5
```

## Texto incompatível

- Com `three` como quantidade, o programa para na primeira linha com `ValueError: invalid literal for int() with base 10: 'three'`.
- Com `2.5` como quantidade, também há um `ValueError`: `int()` não aceita um texto com parte decimal.
- Com `2,5` como preço, `float()` também falha, porque o Python espera um ponto.

## Por que funciona

- `input()` sempre devolve texto, então cada resposta é convertida antes do cálculo.
- A quantidade é uma contagem, então usa `int()`. O preço pode ter parte decimal, então usa `float()`.
- Um `int` multiplicado por um `float` dá um `float`. Para dinheiro de verdade, um capítulo posterior mostra `Decimal`.
