# Joins, agregações e relacionamentos de dados: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/19-joins-aggregations-and-data-relationships/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [group_counts.py](group_counts.py).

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

### Saída

```text
Filter in ON: [('A', 2), ('B', 0), ('C', 0)]
Filter in WHERE: [('A', 2)]
Unknown group: FOREIGN KEY constraint failed
```

## Por que funciona

- Em `ON`, a condição só decide quais tarefas se juntam. B e C mantêm uma linha com tarefa nula, e `COUNT(tasks.id)` não conta valores nulos.
- Em `WHERE`, o filtro é aplicado depois da junção. Para B, `done` é 0; para C, é nulo. Nenhum é verdadeiro, então os dois grupos somem, e o relatório esconderia justamente os grupos sem progresso.

## Respostas

1. Sem essa verificação, a tarefa do grupo 99 seria gravada. Ela não apareceria em nenhum relatório por grupo, os totais não fechariam, e ninguém saberia de quem ela é. No SQLite, a verificação só existe nas conexões que a ativam, então cada uma precisa fazer isso.
