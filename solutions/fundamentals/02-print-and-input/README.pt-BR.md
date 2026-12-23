# Saída com `print()` e Entrada com `input()`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../fundamentals/02-print-and-input/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [learning_check_in.py](learning_check_in.py).

```python
learner_name = input("What is your name? ")
study_topic = input("Which Python topic do you want to study? ")
practice_minutes = input("How many minutes do you plan to practice? ")

print()
print("LEARNING CHECK-IN")
print("Name:", learner_name)
print("Topic:", study_topic)
print("Minutes:", practice_minutes)
print("Study", "Understand", "Practice", sep=" -> ")
print("Starting", end="...")
print("Ready!")
```

### Exemplo de execução

O texto depois de cada pergunta foi digitado pelo usuário.

```text
What is your name? Maya
Which Python topic do you want to study? print()
How many minutes do you plan to practice? 30

LEARNING CHECK-IN
Name: Maya
Topic: print()
Minutes: 30
Study -> Understand -> Practice
Starting...Ready!
```

## Por que funciona

- `input()` mostra a pergunta, espera e devolve o texto digitado. As três respostas ficam em variáveis porque são usadas depois.
- `practice_minutes` é texto, mesmo quando o usuário digita só números. Isso basta aqui, porque o programa só o mostra.
- `print()` sem argumentos imprime só o fim de uma linha, e assim cria a linha em branco.
- `sep=" -> "` fica entre os valores. `end="..."` substitui a quebra de linha, então `Ready!` continua na mesma linha.
