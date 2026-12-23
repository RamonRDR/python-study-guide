# Fundamentos de resolução de problemas: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../problem-solving-and-live-coding/01-problem-solving-fundamentals/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [qualifying_days.py](qualifying_days.py).

```python
def count_qualifying_days(minutes_by_day: list[int], goal: int = 20) -> int:
    days = 0
    for minutes in minutes_by_day:
        if minutes >= goal:
            days += 1
    return days


cases = [
    ([12, 20, 25], 2),
    ([20, 5, 20, 19], 2),
    ([], 0),
    ([1, 2], 0),
]
for minutes_by_day, expected in cases:
    result = count_qualifying_days(minutes_by_day)
    print(minutes_by_day, result, result == expected)
```

### Saída

```text
[12, 20, 25] 2 True
[20, 5, 20, 19] 2 True
[] 0 True
[1, 2] 0 True
```

## Exemplos e plano

- `[12, 20, 25]` com a meta 20: 20 e 25 se qualificam, então a resposta é 2.
- `[20, 5, 20, 19]`: os dois valores 20 se qualificam, e 19 não. A resposta é 2.
- Pseudocódigo: comece a contagem em zero; para cada valor, se for pelo menos a meta, some um; devolva a contagem.

## Por que funciona

- O filtro é o mesmo nos dois contratos. O que muda é a unidade da resposta: `total += minutes` soma minutos e dá 45, e `days += 1` conta dias e dá 2.
- O valor 20 testa o limite, e 19 fica logo abaixo dele. A lista vazia dá zero sem um caso especial.
