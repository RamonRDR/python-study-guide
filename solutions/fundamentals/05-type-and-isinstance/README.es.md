# `type()` e `isinstance()`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../fundamentals/05-type-and-isinstance/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [value_inspector.py](value_inspector.py).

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

### Salida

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

## Por qué funciona

- `type()` responde "¿cuál es el tipo exacto?". Para `is_published`, es `bool`.
- `isinstance()` responde "¿pertenece a este tipo o a uno derivado de él?". En Python, `bool` deriva de `int`, así que la respuesta es `True`.
- Los dos resultados no son contradictorios porque responden a preguntas diferentes.
- La tupla `(int, float)` significa "uno de estos tipos", así que acepta `5` y `0.75`. También aceptaría `True`, por el motivo anterior.
