# Variáveis e Nomes: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../fundamentals/03-variables-and-naming/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_session.py](study_session.py).

```python
GUIDE_NAME = "Python Study Guide"

learner_name = input("What is your name? ")
study_topic = input("Which topic will you study? ")
practice_minutes = input("How many minutes will you practice? ")

print()
print("Guide:", GUIDE_NAME)
print("Learner:", learner_name)
print("Topic:", study_topic)
print("Minutes:", practice_minutes)

study_topic = "Review completed"
print("Updated topic:", study_topic)
```

### Exemplo de execução

O texto depois de cada pergunta foi digitado pelo usuário.

```text
What is your name? Maya
Which topic will you study? Variables
How many minutes will you practice? 45

Guide: Python Study Guide
Learner: Maya
Topic: Variables
Minutes: 45
Updated topic: Review completed
```

## Por que funciona

- `GUIDE_NAME` usa letras maiúsculas porque o programa não pretende mudá-lo. Isso é uma convenção: o Python não impede a mudança.
- A segunda atribuição a `study_topic` faz o nome se referir a um novo valor. O primeiro `print()` já foi executado, então a linha dele não muda.
- Com `x` no lugar de `study_topic`, o programa continua funcionando, mas quem lê precisa procurar a atribuição para descobrir o que `x` significa. Um bom nome ajuda as pessoas, não o Python.
