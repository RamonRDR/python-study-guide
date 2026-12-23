# Joins, Aggregations and Data Relationships: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/19-joins-aggregations-and-data-relationships/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [group_counts.py](group_counts.py).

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

### Output

```text
Filter in ON: [('A', 2), ('B', 0), ('C', 0)]
Filter in WHERE: [('A', 2)]
Unknown group: FOREIGN KEY constraint failed
```

## Why it works

- In `ON`, the condition only decides which tasks join. B and C keep one row with a null task, and `COUNT(tasks.id)` does not count null values.
- In `WHERE`, the filter runs after the join. For B, `done` is 0; for C, it is null. Neither is true, so the two groups disappear, and the report would hide exactly the groups without progress.

## Answers

1. Without the enforcement, the task of group 99 would be stored. It would not appear in any report by group, the totals would not match, and nobody would know who owns it. In SQLite, the check exists only in connections that activate it, so each one must do so.
