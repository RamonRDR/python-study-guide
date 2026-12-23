# Complexidade algorítmica: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../problem-solving-and-live-coding/03-algorithmic-complexity/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [growth.py](growth.py).

```python
def count_matches(values: list[int], target: int) -> int:
    count = 0
    for value in values:
        if value == target:
            count += 1
    return count


def list_matches(values: list[int], target: int) -> list[int]:
    return [value for value in values if value == target]


for size in (4, 8, 16):
    scan = sum(1 for _ in range(size))
    two_scans = scan + sum(1 for _ in range(size))
    pairs = sum(1 for _ in range(size) for _ in range(size))
    halvings, remaining = 0, size
    while remaining > 1:
        remaining //= 2
        halvings += 1
    print(f"n={size}: scan {scan}, two scans {two_scans}, pairs {pairs}, halvings {halvings}")

same = [7] * 8
print(count_matches(same, 7), list_matches(same, 7))
```

### Saída

```text
n=4: scan 4, two scans 8, pairs 16, halvings 2
n=8: scan 8, two scans 16, pairs 64, halvings 3
n=16: scan 16, two scans 32, pairs 256, halvings 4
8 [7, 7, 7, 7, 7, 7, 7, 7]
```

## Por que funciona

- De n = 4 para n = 8, a varredura dobra, os pares ficam quatro vezes maiores e a divisão ao meio ganha um passo.
- Duas varreduras independentes fazem 2n visitas. Quando n dobra, 2n também só dobra. A constante 2 não muda a forma do crescimento, então a classe é O(n). Os pares são O(n²) porque um laço é executado inteiro dentro do outro.
- As duas funções visitam n valores. `count_matches()` guarda um número: O(1) de espaço auxiliar e de saída. `list_matches()` pode devolver n valores, como no exemplo: a saída é O(n), e o espaço auxiliar, sem a saída, continua O(1). Diga qual dos dois você está contando.
