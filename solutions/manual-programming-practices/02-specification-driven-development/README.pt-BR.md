# Desenvolvimento orientado por especificações: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../manual-programming-practices/02-specification-driven-development/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

Este exemplo especifica `pages_per_day(total_pages, days)`. A sua função será outra: compare as partes da especificação.

## Solução

Arquivo: [pages_per_day.py](pages_per_day.py).

```python
def pages_per_day(total_pages: int, days: int) -> int:
    if type(total_pages) is not int or type(days) is not int:
        raise TypeError("both values must be integers")
    if total_pages < 0 or days < 1:
        raise ValueError("total_pages must be 0 or more and days must be 1 or more")
    return (total_pages + days - 1) // days


def outcome(total_pages: object, days: object) -> int | str:
    try:
        return pages_per_day(total_pages, days)
    except (TypeError, ValueError) as error:
        return type(error).__name__


criteria = [
    ((20, 7), 3),
    ((20, 5), 4),
    ((0, 5), 0),
    ((1, 1), 1),
    ((1, 30), 1),
    ((-1, 5), "ValueError"),
    ((20, 0), "ValueError"),
    (("20", 5), "TypeError"),
    ((20, 5.0), "TypeError"),
    ((20, True), "TypeError"),
    ((-1, "5"), "TypeError"),
]
for values, expected in criteria:
    assert outcome(*values) == expected, values
print(len(criteria), "criteria passed")
```

### Saída

```text
11 criteria passed
```

## Requisitos

- **R1:** devolver as páginas para ler por dia e terminar um livro nos dias informados, com arredondamento para cima.
- **R2:** aceitar só `int`, e não `bool`. Qualquer outro tipo gera `TypeError`.
- **R3:** `total_pages` é 0 ou mais, e `days` é 1 ou mais. Caso contrário, gerar `ValueError`. O erro de tipo vem primeiro.
- **Fora do escopo:** dias de descanso, datas, páginas já lidas e qualquer saída na tela.

## Critérios de aceitação

- **Normal:** (20, 7) dá 3, e (20, 5) dá 4.
- **Limite:** (0, 5) dá 0, (1, 1) dá 1 e (1, 30) dá 1.
- **Valor inválido:** (-1, 5) e (20, 0) geram `ValueError`.
- **Tipo inválido:** ("20", 5), (20, 5.0), (20, True) e (-1, "5") geram `TypeError`.

## Por que funciona

- Outra pessoa consegue implementar isto sem perguntar nada. "Arredondamento para cima" é a decisão que um pedido curto costuma esquecer: com 20 páginas e 7 dias, 2 páginas por dia não terminariam o livro.
- **O pedido para aceitar `"20"`:** primeiro pergunte o motivo. Se o texto vem de um formulário, converta lá e mantenha a função rígida. Se o contrato muda de verdade, edite R2 e os critérios de tipo inválido, mude os testes e veja que falham, e só então mude o código.
