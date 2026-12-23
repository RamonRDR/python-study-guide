# Project 06 · File Organizer: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../practical-projects/06-file-organizer/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

The code below uses the module of the project without changing it, so run it from a copy of this repository. In your own project, you can add the same functions to the module and write the checks as tests.

## Solution

File: [dry_run.py](dry_run.py).

```python
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "06-file-organizer"
sys.path.insert(0, str(PROJECT))

from file_organizer import FileCategory, MoveAction, OrganizationPlan


def render_dry_run(plan: OrganizationPlan) -> str:
    """Describe a plan. It reads only the plan, and never the disk."""
    lines = [f"Planned moves: {plan.planned_count}"]
    lines += [f"- {item.source.name} -> {item.category.value}/" for item in plan.actions]
    lines.append(f"Skipped collisions: {plan.skipped_collision_count}")
    lines += [f"- {path.name}" for path in plan.skipped_collisions]
    lines.append(f"Ignored symlinks: {plan.ignored_symlink_count}")
    lines += [f"- {path.name}" for path in plan.ignored_symlinks]
    return "\n".join(lines) + "\n"


# This folder does not exist, which proves that the function does not need it.
root = Path("fictional-folder").absolute()


def move(name: str, category: FileCategory) -> MoveAction:
    return MoveAction(root / name, root / category.value / name, category)


empty = OrganizationPlan(root, (), (), ())
plan = OrganizationPlan(
    source_directory=root,
    actions=(move("notes.txt", FileCategory.DOCUMENTS), move("orders.csv", FileCategory.DATA)),
    skipped_collisions=(root / "photo.png",),
    ignored_symlinks=(root / "shortcut",),
)

print(render_dry_run(plan), end="")
assert render_dry_run(empty) == "Planned moves: 0\nSkipped collisions: 0\nIgnored symlinks: 0\n"
assert render_dry_run(plan) == render_dry_run(plan)
assert not root.exists()
print("Checks passed")
```

### Output

```text
Planned moves: 2
- notes.txt -> documents/
- orders.csv -> data/
Skipped collisions: 1
- photo.png
Ignored symlinks: 1
- shortcut
Checks passed
```

## Extension challenges: the contract of each one

- **Configurable suffixes:** one suffix belongs to one category, written in lowercase and with a dot. A repeated suffix is an error. Test `.tar.gz` before `.gz`.
- **Categories of the user:** the name becomes a folder, so accept only one simple name. Reject `/`, `..`, reserved names and two names that differ only in case.
- **Plan in JSON:** store a version, relative paths, and the size and modification time of each source. On import, rebuild `OrganizationPlan`, so that its rules run again, and refuse the whole plan if one source changed.
- **Journal:** write the intention before each move and the confirmation after it. After a crash, an intention without a confirmation is the only file to investigate.
- **Recursive search:** do not enter the category folders or links, and decide what happens with two files of the same name in different folders. Keeping the relative path in the destination avoids the collision.
- **Duplicates by checksum:** compare the size first and calculate SHA-256 only for equal sizes, in blocks. Report the duplicates and never delete them automatically.
- **Recovery tool:** list the entries that start with `.fo-stage-` and `.fo-recovery-`, show the original name when it is known, and ask before each restoration. Never write over an existing file.
- **Transactions in another domain:** in a database, `COMMIT` publishes all the changes at once and `ROLLBACK` undoes them. A folder has no such operation for several files, so the organizer needs a plan, checks and recovery.

## Why it works

- The plan already has everything in a fixed order, so the renderer has no decision to make. This is the advantage of separating the plan from the execution.
- The text shows only names. The complete path could reveal the name of the user of the computer.
