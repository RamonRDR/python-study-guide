# Cómo Ejecuta Python un Programa: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../fundamentals/01-how-python-runs-a-program/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [first_steps.py](first_steps.py).

```python
print("Python is running.")
print("I wrote this program.")
print("I changed the program.")
print("I ran it from the terminal.")
```

### Salida

```text
Python is running.
I wrote this program.
I changed the program.
I ran it from the terminal.
```

## El error deliberado

- En los pasos 6 y 7, la última línea es `print("I ran it from the terminal.)`, sin las comillas finales. Python informa algo como `File "first_steps.py", line 4` y `SyntaxError: unterminated string literal (detected at line 4)`. Las palabras exactas pueden cambiar entre versiones de Python.
- Léelo en este orden: el nombre del archivo (`first_steps.py`), el número de línea (4), el tipo de error (`SyntaxError`) y el mensaje, que dice que un texto empezó y no terminó.

## Por qué funciona

- Python ejecuta las líneas de arriba abajo, así que la salida tiene el mismo orden que el archivo.
- La nueva tercera línea solo aparece después de guardar y ejecutar otra vez: Python lee el archivo guardado, no el texto del editor.
- Con el error de sintaxis no se imprime ninguna línea, ni siquiera las tres primeras. Python comprueba el archivo completo antes de ejecutar la primera instrucción.
