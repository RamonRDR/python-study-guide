# Parâmetros e Argumentos: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../functions/02-parameters-and-arguments/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_card.py](study_card.py).

```python
def show_study_card(topic, minutes):
    print("Topic:", topic)
    print("Minutes:", minutes)


show_study_card("Python", 45)
show_study_card(topic="SQL", minutes=30)
```

### Saída

```text
Topic: Python
Minutes: 45
Topic: SQL
Minutes: 30
```

## Respostas

1. `name`.
2. `"Maya"`.
3. Sim. Cada chamada associa o parâmetro de novo, como `topic` mostra no exercício.
4. A ordem: o primeiro argumento vai para o primeiro parâmetro, o segundo para o segundo.
5. Eles mostram o significado de cada valor na chamada, e a ordem deixa de importar.
6. Não. `show_study_card(topic="SQL", 30)` é um `SyntaxError`.
7. O Python lança `TypeError` e cita o argumento que falta. O corpo não é executado.
8. O Python lança `TypeError`, por exemplo em `show_study_card("SQL", topic="Python")`: vários valores para o argumento `topic`.
9. Não. O valor é passado, não o nome da variável.
10. Sim, qualquer objeto pode ser um argumento. A função recebe a mesma lista, então uma mudança dentro dela aparece fora.
