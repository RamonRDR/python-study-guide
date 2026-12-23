# Métodos Comunes de Strings: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../strings-and-numbers/02-common-string-methods/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [text_methods_practice.py](text_methods_practice.py).

```python
raw_text = "  Python,practice,python  "

print(f"Original: [{raw_text}]")

clean_text = raw_text.strip()
print("Clean:", clean_text)

lowercase_text = clean_text.lower()
print("Lowercase:", lowercase_text)
print("Python count:", lowercase_text.count("python"))

print("Replaced:", clean_text.replace(",", " | "))
print("Starts with Python:", clean_text.startswith("Python"))
print("Ends with python:", clean_text.endswith("python"))

parts = clean_text.split(",")
print("Parts:", parts)
print("Joined:", " -> ".join(parts))
```

### Salida

```text
Original: [  Python,practice,python  ]
Clean: Python,practice,python
Lowercase: python,practice,python
Python count: 2
Replaced: Python | practice | python
Starts with Python: True
Ends with python: True
Parts: ['Python', 'practice', 'python']
Joined: Python -> practice -> python
```

## Por qué funciona

- Una cadena nunca cambia. Cada método devuelve un texto nuevo, así que los resultados que se usan otra vez tienen sus propios nombres.
- Los corchetes hacen visibles los espacios exteriores. Sin ellos, el texto original y el limpio parecen iguales.
- El conteo usa la versión en minúsculas. En el texto limpio, `count("python")` encuentra solo una, porque `Python` tiene mayúscula.
- `split()` pertenece al texto y `join()` pertenece al separador.
