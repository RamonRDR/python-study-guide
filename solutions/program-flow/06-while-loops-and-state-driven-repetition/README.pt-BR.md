# Loops `while` e Repetição Guiada por Estado: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../program-flow/06-while-loops-and-state-driven-repetition/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [progress_tracker.py](progress_tracker.py).

```python
completed = 0
target = 4

while completed < target:
    completed += 1
    print("Completed:", completed)

print("Target reached")
```

### Saída

```text
Completed: 1
Completed: 2
Completed: 3
Completed: 4
Target reached
```

## Respostas

1. `completed` é `0` e `target` é `4`.
2. `completed < target`.
3. `completed += 1`. Sem ela, a condição seria verdadeira para sempre.
4. `completed` igual a `4`, porque `4 < 4` é falso.
5. Não. O Python avalia a condição antes da primeira iteração, vê que é falsa e imprime só `Target reached`.
