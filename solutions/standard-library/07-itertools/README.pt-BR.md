# Projetando Pipelines Lazy de Iteradores com `itertools`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../standard-library/07-itertools/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [event_pipeline.py](event_pipeline.py).

```python
from itertools import chain, groupby, islice, pairwise


def classify(previous: int, current: int) -> str:
    if current > previous:
        return "up"
    if current < previous:
        return "down"
    return "same"


pages = [[10, 12, 15], [15, 15, 11], [9, 9], [14, 20]]
measurements = chain.from_iterable(pages)

# list() materializes only eight values here. The rest was not read yet.
preview = list(islice(measurements, 8))
print("Preview:", preview)

# The preview consumed its values, so put them back in front of the rest.
complete = chain(preview, measurements)

changes = (classify(previous, current) for previous, current in pairwise(complete))
for change, run in groupby(changes):
    print(f"{change}: {sum(1 for _ in run)}")
```

### Saída

```text
Preview: [10, 12, 15, 15, 15, 11, 9, 9]
up: 2
same: 2
down: 2
same: 1
up: 2
```

## Por que funciona

- Dez medições têm nove diferenças, e as sequências somam nove: 2 + 2 + 2 + 1 + 2.
- `groupby()` agrupa só vizinhos. Por isso `up` aparece duas vezes, que é o que um resumo de sequências consecutivas precisa. Não ordene antes dele aqui.
- Bônus, consumo: `islice()` consome oito valores de `measurements`, e `chain`, `pairwise()`, o gerador e `groupby()` pedem um valor por vez só quando o último `for` é executado. Cada `run` precisa ser consumido antes do grupo seguinte.
- Bônus, materialização: só `list(islice(...))` guarda valores, e nunca mais de oito. `sum(1 for _ in run)` conta sem uma lista.
