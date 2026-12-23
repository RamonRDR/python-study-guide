# Bancos de dados relacionais e SQL: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/18-relational-databases-and-sql/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [lesson_checks.py](lesson_checks.py).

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

### Saída

```text
[('HTTP', 20), ('SQL', 20), ('Python', 30)]
duplicate title: UNIQUE constraint failed: lessons.title
null title: NOT NULL constraint failed: lessons.title
zero minutes: CHECK constraint failed: typeof(minutes) = 'integer' AND minutes > 0
Rows: 4
```

## Por que funciona

- HTTP e SQL têm 20 minutos. A segunda coluna do `ORDER BY` decide entre elas, então a ordem é sempre a mesma.
- Depois das três falhas ainda há quatro linhas. Cada `INSERT` rejeitado não deixou nada.

## Respostas

1. **A restrição** protege os dados seja qual for o programa que grava, também quando dois gravam ao mesmo tempo. A mensagem dela é técnica, e ela só vê os dados da tabela.
2. **A validação na aplicação** dá uma mensagem clara antes do banco e pode usar regras que a tabela não conhece. Outro programa pode não passar por ela. Use as duas.
