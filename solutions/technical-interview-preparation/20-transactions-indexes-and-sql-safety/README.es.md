# Transacciones, índices y seguridad en SQL: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/20-transactions-indexes-and-sql-safety/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [transfer_checks.py](transfer_checks.py).

```python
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
```

### Salida

```text
After the transfer: {1: 7, 2: 5}
missing target: missing target {1: 7, 2: 5}
insufficient balance: missing source or insufficient balance {1: 7, 2: 5}
same account: invalid transfer {1: 7, 2: 5}
invalid amount: invalid transfer {1: 7, 2: 5}
Name with a quote: [(2,)]
Injection attempt: []
```

## Por qué funciona

- Con el destino inexistente, el débito ya había ocurrido. `with db` recibe la excepción y deshace todo, así que los saldos siguen en 7 y 5. Sin el rollback, 2 créditos saldrían de la cuenta 1 y no llegarían a ningún sitio.
- `balance >= ?` está en el propio `UPDATE`. Leer primero el saldo y actualizar después dejaría un espacio para otra transferencia entre los dos.
- El marcador envía el nombre como dato. El apóstrofo no termina el texto, y el intento busca a una persona con ese nombre extraño y no encuentra a nadie.
