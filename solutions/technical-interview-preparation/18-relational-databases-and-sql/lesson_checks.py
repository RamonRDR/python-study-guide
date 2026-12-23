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
