# Restrições e casos de borda: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../problem-solving-and-live-coding/02-constraints-and-edge-cases/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [locker.py](locker.py).

```python
MAXIMUM_WEIGHT = 10


def fits_in_locker(weight: int) -> bool:
    if type(weight) is not int:
        raise TypeError("weight must be an integer")
    if weight < 0:
        raise ValueError("weight cannot be negative")
    return 1 <= weight <= MAXIMUM_WEIGHT


def outcome(weight: object) -> bool | str:
    try:
        return fits_in_locker(weight)
    except (TypeError, ValueError) as error:
        return type(error).__name__


for weight in (-1, 0, 1, 5, 10, 11, 2.5, True, "5"):
    print(repr(weight), outcome(weight))
```

### Saída

```text
-1 ValueError
0 False
1 True
5 True
10 True
11 False
2.5 TypeError
True TypeError
'5' TypeError
```

## Tabela de limites

| Peso | Esperado |
| --- | --- |
| -1 | `ValueError` |
| 0 | `False` |
| 1 | `True` |
| 5 | `True` |
| 10 | `True` |
| 11 | `False` |
| 2.5 | `TypeError` |
| `True` | `TypeError` |
| `"5"` | `TypeError` |

## Por que funciona

- Esta solução decidiu que 0 e 11 são pesos reais que o armário recusa, então devolvem `False`. Um peso negativo não existe, então é um erro. Outra política é aceitável se você a escrever antes do código.
- Os pesos 1 e 10 detectam a troca de `<=` por `<`: devolveriam `False`. O peso 5 dá `True` com os dois operadores, então um valor típico sozinho não revela nada sobre os limites.
