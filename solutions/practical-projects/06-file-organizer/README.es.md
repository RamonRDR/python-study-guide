# Proyecto 06 · Organizador de Archivos: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../practical-projects/06-file-organizer/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

El código de abajo usa el módulo del proyecto sin cambiarlo, así que ejecútalo desde una copia de este repositorio. En tu proyecto, puedes añadir las mismas funciones al módulo y escribir las comprobaciones como pruebas.

## Solución

Archivo: [dry_run.py](dry_run.py).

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

### Salida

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

## Retos de extensión: el contrato de cada uno

- **Sufijos configurables:** un sufijo pertenece a una categoría, escrito en minúsculas y con punto. Un sufijo repetido es un error. Prueba `.tar.gz` antes de `.gz`.
- **Categorías del usuario:** el nombre se convierte en una carpeta, así que acepta solo un nombre simple. Rechaza `/`, `..`, nombres reservados y dos nombres que solo se diferencian en las mayúsculas.
- **Plan en JSON:** guarda una versión, rutas relativas, y el tamaño y la fecha de modificación de cada origen. Al importar, crea de nuevo `OrganizationPlan`, para que sus reglas se apliquen otra vez, y rechaza el plan completo si un origen cambió.
- **Diario:** escribe la intención antes de cada movimiento y la confirmación después. Tras una caída, una intención sin confirmación es el único archivo que hay que investigar.
- **Búsqueda recursiva:** no entres en las carpetas de categoría ni en enlaces, y decide qué pasa con dos archivos del mismo nombre en carpetas diferentes. Conservar la ruta relativa en el destino evita la colisión.
- **Duplicados por checksum:** compara primero el tamaño y calcula SHA-256 solo para tamaños iguales, en bloques. Informa de los duplicados y nunca los borres automáticamente.
- **Herramienta de recuperación:** lista las entradas que empiezan por `.fo-stage-` y `.fo-recovery-`, muestra el nombre original cuando se conoce y pregunta antes de cada restauración. Nunca escribas sobre un archivo existente.
- **Transacciones en otro dominio:** en una base de datos, `COMMIT` publica todos los cambios a la vez y `ROLLBACK` los deshace. Una carpeta no tiene esa operación para varios archivos, así que el organizador necesita un plan, comprobaciones y recuperación.

## Por qué funciona

- El plan ya tiene todo en un orden fijo, así que el renderizador no tiene que decidir nada. Esta es la ventaja de separar el plan de la ejecución.
- El texto muestra solo nombres. La ruta completa podría revelar el nombre del usuario del equipo.
