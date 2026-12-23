# Iteradores, geradores e comprehensions: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/11-iterators-generators-and-comprehensions/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [recorded_stream.py](recorded_stream.py).

```python
from collections.abc import Iterable, Iterator


def recorded(values: Iterable[int], consumed: list[int]) -> Iterator[int]:
    for value in values:
        consumed.append(value)
        yield value


def eligible_rows(rows: Iterable[int], minimum: int) -> Iterator[int]:
    for row in rows:
        if row >= minimum:
            yield row


consumed: list[int] = []
stream = eligible_rows(recorded([0, 3, 1, 4], consumed), 3)
print("Before next:", consumed)
print("First:", next(stream), "consumed:", consumed)
print("Rest:", list(stream), "consumed:", consumed)
print("Exhausted:", list(stream), next(stream, "no more values"))
print("Empty input:", list(eligible_rows([], 3)))
```

### Saída

```text
Before next: []
First: 3 consumed: [0, 3]
Rest: [4] consumed: [0, 3, 1, 4]
Exhausted: [] no more values
Empty input: []
```

## Por que funciona

- Criar o gerador não consome nada. O primeiro `next()` lê 0, descarta, lê 3 e para ali.
- Um gerador esgotado continua esgotado. Para percorrer os dados de novo, crie outro gerador a partir da fonte.

## Respostas

1. Em um fluxo grande, `[row for row in rows if row >= 3]` lê tudo e guarda todos os resultados antes de você receber o primeiro. O gerador entrega o primeiro assim que o encontra e mantém uma linha por vez.
2. Uma lista se justifica quando você precisa do tamanho, de um índice, de percorrer os dados mais de uma vez ou de ordenar, e quando a fonte será fechada antes do uso.
