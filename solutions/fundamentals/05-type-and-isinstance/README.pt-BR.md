# `type()` e `isinstance()`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../fundamentals/05-type-and-isinstance/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [value_inspector.py](value_inspector.py).

```python
guide_name = "Python Study Guide"
chapter_number = 5
completion_rate = 0.75
is_published = True
review_note = None

print(guide_name, type(guide_name))
print(chapter_number, type(chapter_number))
print(completion_rate, type(completion_rate))
print(is_published, type(is_published))
print(review_note, type(review_note))

print("guide_name is str:", isinstance(guide_name, str))
print("chapter_number is a number:", isinstance(chapter_number, (int, float)))
print("completion_rate is a number:", isinstance(completion_rate, (int, float)))

print("Exact type of is_published:", type(is_published))
print("is_published belongs to int:", isinstance(is_published, int))
```

### Saída

```text
Python Study Guide <class 'str'>
5 <class 'int'>
0.75 <class 'float'>
True <class 'bool'>
None <class 'NoneType'>
guide_name is str: True
chapter_number is a number: True
completion_rate is a number: True
Exact type of is_published: <class 'bool'>
is_published belongs to int: True
```

## Por que funciona

- `type()` responde "qual é o tipo exato?". Para `is_published`, é `bool`.
- `isinstance()` responde "pertence a este tipo ou a um derivado dele?". No Python, `bool` deriva de `int`, então a resposta é `True`.
- Os dois resultados não são contraditórios porque respondem a perguntas diferentes.
- A tupla `(int, float)` significa "um destes tipos", então aceita `5` e `0.75`. Também aceitaria `True`, pelo motivo acima.
