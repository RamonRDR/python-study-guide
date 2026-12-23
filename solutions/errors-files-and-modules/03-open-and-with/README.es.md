# Abrir Archivos de Forma Segura con `open()` y `with`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../errors-files-and-modules/03-open-and-with/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_notes.py](study_notes.py).

```python
topics = ["exceptions", "files", "context managers"]
file_name = "study_notes.txt"

# "w" creates the file, or empties an old one, so every run starts equal.
with open(file_name, "w", encoding="utf-8") as notes:
    for topic in topics:
        notes.write(topic + "\n")

# "a" keeps the three topics and writes after them.
with open(file_name, "a", encoding="utf-8") as notes:
    notes.write("encodings\n")

with open(file_name, "r", encoding="utf-8") as notes:
    for line in notes:
        print(line.rstrip("\n"))
```

### Salida

```text
exceptions
files
context managers
encodings
```

## Por qué funciona

- `write()` no añade un salto de línea, así que el programa añade `\n`.
- Cada línea leída del archivo conserva su `\n`, y `print()` añade otro. `rstrip("\n")` quita solo el primero y conserva espacios que formen parte del tema.
- `with` cierra el archivo al final de cada bloque, también cuando ocurre un error.

## Respuestas

1. `open()` lanzaría `FileExistsError` y el archivo antiguo no cambiaría. El modo `"x"` es bueno cuando sustituir sería un error.
2. `FileNotFoundError`, que es un tipo de `OSError`.
3. `read()` pone todo el contenido en la memoria a la vez. El bucle mantiene solo una línea cada vez.
