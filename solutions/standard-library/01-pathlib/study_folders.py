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
