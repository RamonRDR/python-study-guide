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
