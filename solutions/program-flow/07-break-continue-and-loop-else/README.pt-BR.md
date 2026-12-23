# `break`, `continue` e `else` de Loops: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../program-flow/07-break-continue-and-loop-else/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [task_codes.py](task_codes.py).

```python
task_codes = ["A10", "B20", "SKIP", "C30", "STOP", "D40"]

for task_code in task_codes:
    if task_code == "SKIP":
        continue
    if task_code == "STOP":
        break
    print(task_code)
else:
    print("All tasks processed")
```

### Saída

```text
A10
B20
C30
```

## Sem STOP

O laço chega ao fim da lista, então `D40` também aparece, e o `else` imprime `All tasks processed` depois dele. `SKIP` continua sem aparecer.

## Por que funciona

- `continue` abandona só a iteração atual. `break` abandona o laço inteiro, então `D40` nunca é lido.
- O `else` tem o mesmo recuo do `for`. Ele significa "nenhum `break` aconteceu", não "o último `if` foi falso".
