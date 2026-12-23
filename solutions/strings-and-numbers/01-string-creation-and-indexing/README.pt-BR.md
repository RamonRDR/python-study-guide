# Criação e Indexação de Strings: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../strings-and-numbers/01-string-creation-and-indexing/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [text_inspector.py](text_inspector.py).

```python
text = "Python practice"

print("Text:", text)
print("Length:", len(text))
print("First:", text[0])
print("Last:", text[-1])
print("First six:", text[:6])
print("Second word:", text[7:])
print("Every second:", text[::2])
print("Indexed type:", type(text[0]))
```

### Saída · text_inspector.py

```text
Text: Python practice
Length: 15
First: P
Last: e
First six: Python
Second word: practice
Every second: Pto rcie
Indexed type: <class 'str'>
```

Arquivo: [stretch_code.py](stretch_code.py).

```python
code = "AB-2048"

prefix = code[:2]
separator = code[2]
number_text = code[3:]

print("Prefix:", prefix)
print("Separator:", separator)
print("Number text:", number_text)
```

### Saída · stretch_code.py

```text
Prefix: AB
Separator: -
Number text: 2048
```

## Por que funciona

- O primeiro índice é `0`, e `-1` é sempre o último item, seja qual for o tamanho.
- O fim de uma fatia não é incluído: `text[:6]` tem as posições 0 a 5. O espaço está na posição 6, então a segunda palavra começa na 7.
- O Python não tem um tipo separado para um caractere: `text[0]` é um `str` de tamanho 1.
- No desafio extra, as posições fixas só funcionam porque o código sempre tem duas letras e um hífen.
