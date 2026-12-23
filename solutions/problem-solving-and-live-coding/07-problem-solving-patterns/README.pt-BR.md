# Padrões de resolução de problemas: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../problem-solving-and-live-coding/07-problem-solving-patterns/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [patterns_practice.py](patterns_practice.py).

```python
from itertools import combinations


def count_labels(labels: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return counts


def has_pair(values: list[int], target: int) -> bool:
    left, right = 0, len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return True
        if total < target:
            left += 1
        else:
            right -= 1
    return False


def best_window(values: list[int], size: int) -> int:
    if type(size) is not int:
        raise TypeError("size must be an integer")
    if not 1 <= size <= len(values):
        raise ValueError("size must be from 1 to the length of the list")
    current = 0
    for index in range(size):
        current += values[index]
    best = current
    for index in range(size, len(values)):
        current += values[index] - values[index - size]
        best = max(best, current)
    return best


def has_pair_slow(values: list[int], target: int) -> bool:
    return any(left + right == target for left, right in combinations(values, 2))


def best_window_slow(values: list[int], size: int) -> int:
    return max(sum(values[start : start + size]) for start in range(len(values) - size + 1))


print(count_labels(["a", "b", "a"]), count_labels([]))

for values, target in (([1, 3, 6, 8], 9), ([1, 3, 6, 8], 5), ([4, 4], 8), ([4], 8)):
    result = has_pair(values, target)
    assert result == has_pair_slow(values, target)
    print(values, target, result)

for values, size in (([4, -1, 3, 2], 2), ([-5, -2, -9], 2), ([4, -1, 3, 2], 4)):
    result = best_window(values, size)
    assert result == best_window_slow(values, size)
    print(values, size, result)
```

### Saída

```text
{'a': 2, 'b': 1} {}
[1, 3, 6, 8] 9 True
[1, 3, 6, 8] 5 False
[4, 4] 8 True
[4] 8 False
[4, -1, 3, 2] 2 5
[-5, -2, -9] 2 -7
[4, -1, 3, 2] 4 8
```

## Rastreios

- **Mapa de frequência:** `{}` → `{"a": 1}` → `{"a": 1, "b": 1}` → `{"a": 2, "b": 1}`.
- **Dois ponteiros, alvo 9:** 1 + 8 é 9, então termina no primeiro passo. Com o alvo 5: 1 + 8 e 1 + 6 passam, 1 + 3 é pouco, e os ponteiros se encontram.
- **Janela de 2 em `[4, -1, 3, 2]`:** 3, depois 3 - 4 + 3 = 2, depois 2 + 1 + 2 = 5.

## Por que funciona

- `[4, 4]` tem um par porque há duas posições. `[4]` não tem, porque `left < right` nunca permite a mesma posição duas vezes.
- Só com números negativos, a melhor soma é -7. Se `best` começasse em zero, a resposta seria uma janela que não existe.
- As versões lentas seguem a definição diretamente, então é fácil ver que estão certas. Comparar as duas em muitas entradas pequenas encontra erros da versão rápida. Só depois dessa comparação vale a pena ganhar velocidade.
