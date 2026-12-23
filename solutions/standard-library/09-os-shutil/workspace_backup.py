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


def build_manifest(source: Path) -> list[tuple[str, int]]:
    """Return the relative path and the size of every file that belongs to the backup."""
    manifest = []
    for folder, folder_names, file_names in os.walk(source, topdown=True):
        # Changing the list in place stops os.walk() from entering these folders.
        folder_names[:] = sorted(name for name in folder_names if name not in SKIPPED_FOLDERS)
        for name in sorted(file_names):
            path = Path(folder) / name
            if path.suffix != ".tmp":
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
        ignore = shutil.ignore_patterns("*.tmp", *SKIPPED_FOLDERS)
        shutil.copytree(source, destination, ignore=ignore, symlinks=True)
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
