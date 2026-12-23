# Joins, agregaciones y relaciones de datos: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/19-joins-aggregations-and-data-relationships/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [group_counts.py](group_counts.py).

```python
from contextlib import closing
import sqlite3

FILTER_IN_ON = """
    SELECT groups.name, COUNT(tasks.id)
    FROM groups LEFT JOIN tasks ON groups.id = tasks.group_id AND tasks.done = 1
    GROUP BY groups.id, groups.name
    ORDER BY groups.name, groups.id
"""
FILTER_IN_WHERE = """
    SELECT groups.name, COUNT(tasks.id)
    FROM groups LEFT JOIN tasks ON groups.id = tasks.group_id
    WHERE tasks.done = 1
    GROUP BY groups.id, groups.name
    ORDER BY groups.name, groups.id
"""

with closing(sqlite3.connect(":memory:", autocommit=True)) as db:
    db.execute("PRAGMA foreign_keys = ON")
    db.execute("CREATE TABLE groups (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    db.execute("""
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY,
            group_id INTEGER NOT NULL REFERENCES groups(id),
            done INTEGER NOT NULL CHECK (done IN (0, 1))
        )
    """)
    db.executemany("INSERT INTO groups VALUES (?, ?)", [(1, "A"), (2, "B"), (3, "C")])
    insert = "INSERT INTO tasks(group_id, done) VALUES (?, ?)"
    db.executemany(insert, [(1, 1), (1, 1), (2, 0), (2, 0)])

    print("Filter in ON:", db.execute(FILTER_IN_ON).fetchall())
    print("Filter in WHERE:", db.execute(FILTER_IN_WHERE).fetchall())
    try:
        db.execute(insert, (99, 1))
    except sqlite3.IntegrityError as error:
        print("Unknown group:", error)
```

### Salida

```text
Filter in ON: [('A', 2), ('B', 0), ('C', 0)]
Filter in WHERE: [('A', 2)]
Unknown group: FOREIGN KEY constraint failed
```

## Por qué funciona

- En `ON`, la condición solo decide qué tareas se unen. B y C conservan una fila con una tarea nula, y `COUNT(tasks.id)` no cuenta valores nulos.
- En `WHERE`, el filtro se aplica después de la unión. Para B, `done` es 0; para C, es nulo. Ninguno es verdadero, así que los dos grupos desaparecen, y el informe ocultaría justo los grupos sin progreso.

## Respuestas

1. Sin esta comprobación, la tarea del grupo 99 se guardaría. No aparecería en ningún informe por grupo, los totales no cuadrarían, y nadie sabría de quién es. En SQLite, la comprobación solo existe en las conexiones que la activan, así que cada una debe hacerlo.
