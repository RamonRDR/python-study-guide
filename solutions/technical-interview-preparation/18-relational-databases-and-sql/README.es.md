# Bases de datos relacionales y SQL: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/18-relational-databases-and-sql/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [lesson_checks.py](lesson_checks.py).

```python
from contextlib import closing
import sqlite3

with closing(sqlite3.connect(":memory:", autocommit=True)) as db:
    db.execute("""
        CREATE TABLE lessons (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL UNIQUE,
            minutes INTEGER NOT NULL CHECK (typeof(minutes) = 'integer' AND minutes > 0)
        )
    """)
    insert = "INSERT INTO lessons(title, minutes) VALUES (?, ?)"
    db.executemany(insert, [("SQL", 20), ("Python", 30), ("HTTP", 20), ("Testing", 45)])

    query = "SELECT title, minutes FROM lessons WHERE minutes <= ? ORDER BY minutes, title"
    print(db.execute(query, (30,)).fetchall())

    for name, row in (
        ("duplicate title", ("SQL", 10)),
        ("null title", (None, 10)),
        ("zero minutes", ("Git", 0)),
    ):
        try:
            db.execute(insert, row)
        except sqlite3.IntegrityError as error:
            print(f"{name}: {error}")
    print("Rows:", db.execute("SELECT COUNT(*) FROM lessons").fetchone()[0])
```

### Salida

```text
[('HTTP', 20), ('SQL', 20), ('Python', 30)]
duplicate title: UNIQUE constraint failed: lessons.title
null title: NOT NULL constraint failed: lessons.title
zero minutes: CHECK constraint failed: typeof(minutes) = 'integer' AND minutes > 0
Rows: 4
```

## Por qué funciona

- HTTP y SQL tienen 20 minutos. La segunda columna de `ORDER BY` decide entre ellas, así que el orden es siempre el mismo.
- Después de los tres fallos todavía hay cuatro filas. Cada `INSERT` rechazado no dejó nada.

## Respuestas

1. **La restricción** protege los datos sea cual sea el programa que escribe, también cuando dos escriben a la vez. Su mensaje es técnico, y solo ve los datos de la tabla.
2. **La validación en la aplicación** da un mensaje claro antes de la base de datos y puede usar reglas que la tabla no conoce. Otro programa puede no pasar por ella. Usa las dos.
