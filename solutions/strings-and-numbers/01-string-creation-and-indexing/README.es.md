# Creación e Indexación de Strings: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../strings-and-numbers/01-string-creation-and-indexing/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [text_inspector.py](text_inspector.py).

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

### Salida · text_inspector.py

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

Archivo: [stretch_code.py](stretch_code.py).

```python
code = "AB-2048"

prefix = code[:2]
separator = code[2]
number_text = code[3:]

print("Prefix:", prefix)
print("Separator:", separator)
print("Number text:", number_text)
```

### Salida · stretch_code.py

```text
Prefix: AB
Separator: -
Number text: 2048
```

## Por qué funciona

- El primer índice es `0`, y `-1` es siempre el último elemento, sea cual sea la longitud.
- El final de un segmento no se incluye: `text[:6]` tiene las posiciones 0 a 5. El espacio está en la posición 6, así que la segunda palabra empieza en la 7.
- Python no tiene un tipo separado para un carácter: `text[0]` es un `str` de longitud 1.
- En el reto adicional, las posiciones fijas solo funcionan porque el código siempre tiene dos letras y un guion.
