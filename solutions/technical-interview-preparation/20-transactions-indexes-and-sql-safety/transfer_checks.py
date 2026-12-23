from contextlib import closing
import sqlite3


def transfer(db: sqlite3.Connection, source: int, target: int, amount: int) -> None:
    if type(amount) is not int or amount <= 0 or source == target:
        raise ValueError("invalid transfer")
    with db:
        debit = db.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ? AND balance >= ?",
            (amount, source, amount),
        )
        if debit.rowcount != 1:
            raise ValueError("missing source or insufficient balance")
        credit = db.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, target)
        )
        if credit.rowcount != 1:
            raise ValueError("missing target")


def balances(db: sqlite3.Connection) -> dict[int, int]:
    return dict(db.execute("SELECT id, balance FROM accounts ORDER BY id"))


with closing(sqlite3.connect(":memory:", autocommit=False)) as db:
    db.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, name TEXT, balance INTEGER)")
    db.executemany("INSERT INTO accounts VALUES (?, ?, ?)", [(1, "A", 10), (2, "O'Neil", 2)])
    db.commit()

    transfer(db, 1, 2, 3)
    print("After the transfer:", balances(db))

    for name, values in (
        ("missing target", (1, 99, 2)),
        ("insufficient balance", (1, 2, 8)),
        ("same account", (1, 1, 1)),
        ("invalid amount", (1, 2, 0)),
    ):
        try:
            transfer(db, *values)
        except ValueError as error:
            print(f"{name}: {error} {balances(db)}")

    query = "SELECT id FROM accounts WHERE name = ?"
    print("Name with a quote:", db.execute(query, ("O'Neil",)).fetchall())
    print("Injection attempt:", db.execute(query, ("' OR '1'='1",)).fetchall())
