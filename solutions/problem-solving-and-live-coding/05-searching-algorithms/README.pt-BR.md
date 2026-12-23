# Algoritmos de busca: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../problem-solving-and-live-coding/05-searching-algorithms/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [searches.py](searches.py).

```python
def linear_search(values: list[int], target: int) -> int:
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values: list[int], target: int, trace: list[str] | None = None) -> int:
    left, right = 0, len(values)
    while left < right:
        if trace is not None:
            trace.append(f"[{left},{right})")
        middle = (left + right) // 2
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle
    if trace is not None:
        trace.append(f"[{left},{right})")
    if left < len(values) and values[left] == target:
        return left
    return -1


values = [2, 4, 4, 7, 9]
for target in (1, 10, 4):
    trace: list[str] = []
    print(target, binary_search(values, target, trace), " ".join(trace))

for values, target in (([], 5), ([5], 5), ([5], 4), ([3, 3, 3], 3)):
    print(values, target, linear_search(values, target), binary_search(values, target))

unsorted = [9, 2, 7]
print(unsorted, 9, linear_search(unsorted, 9), binary_search(unsorted, 9))
```

### Saída

```text
1 -1 [0,5) [0,2) [0,1) [0,0)
10 -1 [0,5) [3,5) [5,5)
4 1 [0,5) [0,2) [0,1) [1,1)
[] 5 -1 -1
[5] 5 0 0
[5] 4 -1 -1
[3, 3, 3] 3 0 0
[9, 2, 7] 9 0 -1
```

## Por que funciona

- O alvo 1 sempre move o limite direito até `[0,0)`: a posição 0 existe, mas guarda 2, então a resposta é -1. O alvo 10 sempre move o limite esquerdo até `[5,5)`: a posição 5 não existe, e `left < len(values)` impede o acesso.
- Com valores iguais, as duas funções devolvem a primeira posição, porque a busca binária continua para a esquerda quando encontra o alvo.
- A última linha mostra a lista não ordenada: 9 está lá, e a busca binária diz -1. Ela descarta metade da lista porque a ordem garante que o alvo não pode estar ali. Sem a ordem, não há garantia, então qualquer resposta está fora do contrato, mesmo quando acerta por acaso.
