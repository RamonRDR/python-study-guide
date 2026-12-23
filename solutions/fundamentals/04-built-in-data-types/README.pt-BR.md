# Tipos de Dados Embutidos: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../fundamentals/04-built-in-data-types/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [chapter_status.py](chapter_status.py).

```python
guide_name = "Python Study Guide"
chapter_number = 4
estimated_minutes = 60.0
is_published = True
review_note = None

print("Guide:", guide_name)
print("Chapter:", chapter_number)
print("Estimated minutes:", estimated_minutes)
print("Published:", is_published)
print("Review note:", review_note)

chapter_number_text = "4"

print("Number result:", chapter_number + chapter_number)
print("Text result:", chapter_number_text + chapter_number_text)
```

### Saída

```text
Guide: Python Study Guide
Chapter: 4
Estimated minutes: 60.0
Published: True
Review note: None
Number result: 8
Text result: 44
```

## Por que funciona

- Os resultados são `8` e `44`. Com dois inteiros, `+` soma. Com dois textos, `+` os junta, um depois do outro.
- `4` e `"4"` parecem iguais quando impressos, mas são de tipos diferentes. As aspas no código fazem a diferença.
- `60.0` é um `float` por causa do ponto decimal, mesmo que o valor seja inteiro.
- `None` diz que ainda não há nota de revisão. Não é o texto `"None"` e não é zero.
