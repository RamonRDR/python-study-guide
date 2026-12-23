# Engineering OS and Filesystem Operations with `os` and `shutil`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../standard-library/09-os-shutil/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [workspace_backup.py](workspace_backup.py).

```python
from collections.abc import Mapping
from dataclasses import dataclass
import os
from pathlib import Path
import shutil
import tempfile

DEFAULT_MODE = "copy"
MODES = {"copy", "dry-run"}
SKIPPED_FOLDERS = {"cache", "__pycache__"}


@dataclass(frozen=True)
class Summary:
    mode: str
    destination: Path
    copied: int
    manifest: list[tuple[str, int]]


def read_mode(environment: Mapping[str, str]) -> str:
    """Read BACKUP_MODE: "copy" (default) or "dry-run"."""
    mode = environment.get("BACKUP_MODE", DEFAULT_MODE)
    if mode not in MODES:
        raise ValueError(f"BACKUP_MODE must be one of {sorted(MODES)}, not {mode!r}")
    return mode


def is_skipped(path: Path) -> bool:
    """The one rule of the backup: the manifest and the copy both use it."""
    if path.is_dir():
        return path.name in SKIPPED_FOLDERS
    return path.name.endswith(".tmp")


def skipped_names(folder: str, names: list[str]) -> set[str]:
    """Answer copytree(), which asks which names of a folder it must ignore."""
    return {name for name in names if is_skipped(Path(folder) / name)}


def build_manifest(source: Path) -> list[tuple[str, int]]:
    """Return the relative path and the size of every file that belongs to the backup."""
    manifest = []
    for folder, folder_names, file_names in os.walk(source, topdown=True):
        # Changing the list in place stops os.walk() from entering these folders.
        folder_names[:] = sorted(name for name in folder_names if not is_skipped(Path(folder) / name))
        for name in sorted(file_names):
            path = Path(folder) / name
            if not is_skipped(path):
                size = os.stat(path, follow_symlinks=False).st_size
                manifest.append((path.relative_to(source).as_posix(), size))
    return manifest


def backup_workspace(source: Path, destination: Path, mode: str) -> Summary:
    """Copy source to a new destination. An existing destination is an error."""
    if not source.is_dir():
        raise FileNotFoundError(f"source folder not found: {source.name}")
    if destination.resolve().is_relative_to(source.resolve()):
        raise ValueError("the destination must be outside the source")
    if destination.exists():
        raise FileExistsError(f"destination already exists: {destination.name}")

    manifest = build_manifest(source)
    if mode == "copy":
        shutil.copytree(source, destination, ignore=skipped_names, symlinks=True)
    copied = len(manifest) if mode == "copy" else 0
    return Summary(mode, destination, copied, manifest)


def show_backup(source: Path, destination: Path, environment: Mapping[str, str]) -> None:
    try:
        summary = backup_workspace(source, destination, read_mode(environment))
    except (FileNotFoundError, FileExistsError, PermissionError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return
    print(f"{summary.mode}: {summary.copied} files copied to {summary.destination.name}")
    for name, size in summary.manifest:
        print(f"  {name} ({size} bytes)")


def main() -> None:
    with tempfile.TemporaryDirectory() as workspace:
        base = Path(workspace)
        source = base / "project"
        files = {
            "notes.txt": b"study",
            "draft.tmp": b"temporary",
            "src/app.py": b"print(1)",
            "src/__pycache__/app.pyc": b"generated",
            "cache/page.html": b"generated",
            "docs/cache": b"a file, not a folder",
            "old.tmp/note.txt": b"kept",
        }
        for name, content in files.items():
            path = source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)

        show_backup(source, base / "backup", {"BACKUP_MODE": "dry-run"})
        show_backup(source, base / "backup", {})
        copied = [path for path in (base / "backup").rglob("*") if path.is_file()]
        print("Files in the destination:", len(copied))
        show_backup(source, base / "backup", {})
        show_backup(base / "missing", base / "other", {})
        show_backup(source, base / "other", {"BACKUP_MODE": "delete"})


if __name__ == "__main__":
    main()
```

### Output

```text
dry-run: 0 files copied to backup
  notes.txt (5 bytes)
  docs/cache (20 bytes)
  old.tmp/note.txt (4 bytes)
  src/app.py (8 bytes)
copy: 4 files copied to backup
  notes.txt (5 bytes)
  docs/cache (20 bytes)
  old.tmp/note.txt (4 bytes)
  src/app.py (8 bytes)
Files in the destination: 4
FileExistsError: destination already exists: backup
FileNotFoundError: source folder not found: missing
ValueError: BACKUP_MODE must be one of ['copy', 'dry-run'], not 'delete'
```

## Extension challenges

- **Dry run and sizes:** both are in the code. The dry run lists the files and creates no destination.
- **External compressor:** `shutil.which("zstd")` returns the path or `None`. With `None`, tell the person and use the ZIP of Python instead.
- **ZIP:** after the copy, `shutil.make_archive(str(destination), "zip", root_dir=destination)` creates `backup.zip` beside the folder.
- **Tests:** `main()` already works in a temporary folder. In a test, replace each `print()` check with an assertion on `Summary` and on the files.
- **Symbolic links:** `symlinks=True` copies the link and not its target, and `os.walk()` does not enter linked folders. A link to a file outside the source is therefore kept as a link, so its content is not in the backup.

## Why it works

- The program receives the environment as a parameter, so a test does not change the real one. In an application, call `show_backup(source, destination, os.environ)`.
- The documented choice is that an existing destination is an error. A merge could mix an old backup with a new one.
- A destination inside the source would be copied into itself, so the function rejects it before writing.
- The program deletes nothing. Only `TemporaryDirectory` removes the folder that it created.
- The manifest and `copytree()` share `is_skipped()`, which treats folders and files separately. `shutil.ignore_patterns()` looks only at the name, so it would also leave out the file `docs/cache` and the folder `old.tmp`. The line `Files in the destination` confirms that the manifest and the copy agree. The `except` names only the expected errors.
