# Funções Numéricas Embutidas: `round()`, `abs()`, `min()`, `max()` e `sum()`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../strings-and-numbers/04-numeric-builtins/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [numeric_report.py](numeric_report.py).

```python
measurements = [12.5, -3.2, 8.75, 4.0]

minimum = min(measurements)
maximum = max(measurements)
total = sum(measurements)

print("Minimum:", minimum)
print("Maximum:", maximum)
print("Total:", total)
print("Minimum magnitude:", abs(minimum))
print("Rounded total:", round(total, 1))
print("Range width:", maximum - minimum)

empty_measurements = []
print("Empty minimum:", min(empty_measurements, default=None))
print("Empty maximum:", max(empty_measurements, default=None))
```

### Saída

```text
Minimum: -3.2
Maximum: 12.5
Total: 22.05
Minimum magnitude: 3.2
Rounded total: 22.1
Range width: 15.7
Empty minimum: None
Empty maximum: None
```

## Por que funciona

- O mínimo e o máximo ficam guardados porque o programa usa cada um duas vezes.
- `abs()` remove o sinal: ele dá a distância até zero.
- No exercício extra, `None` diz "não há medições". O padrão `0` seria errado aqui, porque zero é uma medição possível e ninguém veria a diferença.
- Para uma lista de preços a somar, `0` faz sentido, e `sum([])` já o devolve.
