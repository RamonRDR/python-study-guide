# Como o Python Executa um Programa: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../fundamentals/01-how-python-runs-a-program/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [first_steps.py](first_steps.py).

```python
print("Python is running.")
print("I wrote this program.")
print("I changed the program.")
print("I ran it from the terminal.")
```

### Saída

```text
Python is running.
I wrote this program.
I changed the program.
I ran it from the terminal.
```

## O erro proposital

- Nos passos 6 e 7, a última linha é `print("I ran it from the terminal.)`, sem as aspas finais. O Python informa algo como `File "first_steps.py", line 4` e `SyntaxError: unterminated string literal (detected at line 4)`. As palavras exatas podem mudar entre versões do Python.
- Leia nesta ordem: o nome do arquivo (`first_steps.py`), o número da linha (4), o tipo do erro (`SyntaxError`) e a mensagem, que diz que um texto começou e não terminou.

## Por que funciona

- O Python executa as linhas de cima para baixo, então a saída tem a mesma ordem do arquivo.
- A nova terceira linha só aparece depois de salvar e executar de novo: o Python lê o arquivo salvo, não o texto do editor.
- Com o erro de sintaxe, nenhuma linha é impressa, nem as três primeiras. O Python confere o arquivo inteiro antes de executar a primeira instrução.
