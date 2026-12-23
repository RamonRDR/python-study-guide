# Recursividade: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../problem-solving-and-live-coding/04-recursion/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [countdown.py](countdown.py).

```python
def validate(number: int) -> None:
    if type(number) is not int:
        raise TypeError("number must be an integer")
    if not 0 <= number <= 100:
        raise ValueError("number must be from 0 to 100")


def _count_steps(number: int) -> int:
    if number == 0:
        return 0
    return 1 + _count_steps(number - 1)


def count_steps(number: int) -> int:
    validate(number)
    return _count_steps(number)


def count_steps_with_loop(number: int) -> int:
    validate(number)
    steps = 0
    while number > 0:
        number -= 1
        steps += 1
    return steps


for number in (0, 1, 4, 100):
    print(number, count_steps(number), count_steps_with_loop(number))

try:
    count_steps(-1)
except ValueError as error:
    print("Rejected:", error)
```

### Saída

```text
0 0 0
1 1 1
4 4 4
100 100 100
Rejected: number must be from 0 to 100
```

## Rastreio para n = 4

- Na descida, as chamadas esperam: `4 + sum(3)`, `3 + sum(2)`, `2 + sum(1)`, `1 + sum(0)`.
- O caso base `sum(0)` devolve 0 sem outra chamada. Nesse momento, cinco chamadas estão abertas.
- Na volta, os valores são 0, 1, 3, 6 e 10.

## Por que funciona

- Cada chamada recebe um inteiro uma unidade menor. Um inteiro não negativo que sempre diminui um precisa chegar a 0, que é o caso base. Essa é a prova do progresso.
- Com -1, os valores seriam -2, -3 e assim por diante, afastando-se de 0 até `RecursionError`. A verificação impede isso antes da primeira chamada.
- As duas versões fazem n passos. A recursiva mantém n + 1 chamadas abertas, O(n) de espaço, e o laço mantém dois números, O(1). Para este problema, prefira o laço.
