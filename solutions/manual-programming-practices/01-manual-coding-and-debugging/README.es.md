# Programación manual y depuración: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../manual-programming-practices/01-manual-coding-and-debugging/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [practice.py](practice.py).

```python
def remaining_pages(total_pages, pages_read):
    return total_pages - pages_read


print(remaining_pages(20, 7))
print(remaining_pages(0, 0))
print(remaining_pages(20, 0))
print(remaining_pages(20, 20))
```

### Salida

```text
13
0
20
0
```

## Por qué funciona

- El único defecto era el operador: `+` en lugar de `-`. El caso (20, 0) da 20 con los dos operadores, así que solo no revelaría el defecto. El caso (20, 20) sí.

## Respuestas

1. **Predicciones:** 0, 20 y 0.
2. **Preguntas para anotar:** ¿Qué debe pasar cuando las páginas leídas superan el total? ¿Un número negativo es un error? ¿Se aceptan `"20"`, `7.0` y `True`? Hoy la función devuelve -1 para (20, 21) sin avisar. La próxima lección lo decide.
3. **Error de sintaxis:** un archivo solo con `print("hello"` muestra `SyntaxError: '(' was never closed`. Añade el último paréntesis y ejecútalo de nuevo.
4. **Los tres errores:** con un error de sintaxis, Python no puede leer el archivo y no ejecuta ninguna línea. Con un error de ejecución, el programa empieza y se detiene en una línea, con un traceback. Con un error de lógica, el programa termina normalmente y la respuesta es incorrecta, así que solo la comparación con el valor esperado lo revela.
