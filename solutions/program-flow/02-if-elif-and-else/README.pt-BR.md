# `if`, `elif` e `else`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../program-flow/02-if-elif-and-else/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_decision.py](study_decision.py).

```python
minutes = 42
completed = True
has_notes = False

if completed:
    print("Session completed")

if has_notes:
    print("Notes available")

if minutes >= 60:
    duration = "Long"
elif minutes >= 30:
    duration = "Medium"
else:
    duration = "Short"

print("Duration:", duration)
```

### Saída

```text
Session completed
Duration: Medium
```

## Outros valores iniciais

- Com `minutes = 60`, `completed = False` e `has_notes = True`, a saída é `Notes available` e `Duration: Long`.
- Com `minutes = 29`, `completed = False` e `has_notes = False`, a saída é só `Duration: Short`.

## Por que funciona

- As duas primeiras decisões são independentes, então cada uma tem o próprio `if`. Com `elif`, as notas nunca apareceriam em uma sessão concluída.
- A duração tem uma só resposta, então usa uma cadeia. O Python para na primeira condição verdadeira, e por isso 60 vem antes de 30.
- O `else` garante que `duration` sempre exista na última linha.
