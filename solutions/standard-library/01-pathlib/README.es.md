# Trabajar con Rutas del Sistema de Archivos Usando `pathlib`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../standard-library/01-pathlib/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_folders.py](study_folders.py).

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as temporary_name:
    study = Path(temporary_name) / "study"
    notes = study / "notes"
    archive = study / "archive"
    notes.mkdir(parents=True)
    archive.mkdir()

    (notes / "paths.txt").write_text("Paths are objects.\n", encoding="utf-8")
    (notes / "files.txt").write_text("Always choose an encoding.\n", encoding="utf-8")

    print("Children of notes:")
    for child in sorted(notes.iterdir()):
        print("-", child.name)

    print("Text files:")
    for path in sorted(study.rglob("*.txt")):
        print("-", path.relative_to(study).as_posix())

    print("Content:", (notes / "files.txt").read_text(encoding="utf-8").strip())

print("Still exists:", study.exists())
```

### Salida

```text
Children of notes:
- files.txt
- paths.txt
Text files:
- notes/files.txt
- notes/paths.txt
Content: Always choose an encoding.
Still exists: False
```

## Por qué funciona

- `iterdir()` y `rglob()` no prometen un orden, así que `sorted()` hace estable la salida.
- `as_posix()` muestra `/` en todos los sistemas. Sin él, Windows mostraría `\`.
- La carpeta temporal desaparece al final del bloque `with`, y la última línea lo confirma.

## Respuestas

1. Solo los resultados de `relative_to(study)`, como `notes/files.txt`. Los demás empiezan en la carpeta temporal, cuya ruta es absoluta.
2. `mkdir()`, `write_text()`, `iterdir()`, `rglob()`, `read_text()`, `exists()` y la carpeta temporal acceden al disco. El operador `/`, `.name`, `relative_to()` y `as_posix()` solo trabajan con el texto de la ruta.
3. Otro programa puede borrar el archivo entre las dos llamadas, y puede faltar permiso de lectura. Léelo y trata la excepción.
4. Para analizar o construir una ruta de Windows en Linux o macOS, por ejemplo de un informe, sin acceso a ese disco.
