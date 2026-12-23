# Relational Databases and SQL: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/18-relational-databases-and-sql/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [lesson_checks.py](lesson_checks.py).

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

### Output

```text
[('HTTP', 20), ('SQL', 20), ('Python', 30)]
duplicate title: UNIQUE constraint failed: lessons.title
null title: NOT NULL constraint failed: lessons.title
zero minutes: CHECK constraint failed: typeof(minutes) = 'integer' AND minutes > 0
Rows: 4
```

## Why it works

- HTTP and SQL have 20 minutes. The second column of `ORDER BY` decides between them, so the order is always the same.
- After the three failures there are still four rows. Each rejected `INSERT` left nothing behind.

## Answers

1. **The constraint** protects the data whatever program writes to it, also when two write at the same time. Its message is technical, and it sees only the data of the table.
2. **The validation in the application** gives a clear message before the database and can use rules that the table does not know. Another program can pass around it. Use both.
