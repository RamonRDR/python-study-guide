# Working with Filesystem Paths Using `pathlib`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../standard-library/01-pathlib/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_folders.py](study_folders.py).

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

### Output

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

## Why it works

- `iterdir()` and `rglob()` do not promise an order, so `sorted()` makes the output stable.
- `as_posix()` shows `/` on every system. Without it, Windows would show `\`.
- The temporary folder disappears at the end of the `with` block, and the last line confirms it.

## Answers

1. Only the results of `relative_to(study)`, such as `notes/files.txt`. The others start in the temporary folder, whose path is absolute.
2. `mkdir()`, `write_text()`, `iterdir()`, `rglob()`, `read_text()`, `exists()` and the temporary folder access the disk. The operator `/`, `.name`, `relative_to()` and `as_posix()` only work with the text of the path.
3. Another program can delete the file between the two calls, and the permission to read can be missing. Read it and handle the exception.
4. To study or build a Windows path on Linux or macOS, for example from a report, without access to that disk.
