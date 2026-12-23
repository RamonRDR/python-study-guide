# Tipos de Datos Incorporados: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../fundamentals/04-built-in-data-types/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [chapter_status.py](chapter_status.py).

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

### Salida

```text
Guide: Python Study Guide
Chapter: 4
Estimated minutes: 60.0
Published: True
Review note: None
Number result: 8
Text result: 44
```

## Por qué funciona

- Los resultados son `8` y `44`. Con dos enteros, `+` suma. Con dos textos, `+` los une, uno después del otro.
- `4` y `"4"` parecen iguales al imprimirse, pero son de tipos diferentes. Las comillas en el código marcan la diferencia.
- `60.0` es un `float` por el punto decimal, aunque su valor sea entero.
- `None` dice que todavía no hay nota de revisión. No es el texto `"None"` ni es cero.
