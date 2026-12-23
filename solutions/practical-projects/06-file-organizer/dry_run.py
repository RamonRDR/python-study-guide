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
