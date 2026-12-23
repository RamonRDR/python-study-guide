# Classes and Objects: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/05-classes-and-objects/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [task_session.py](task_session.py).

```python
class TaskSession:
    def __init__(self, topic: str) -> None:
        self.topic = topic
        self.completed = 0

    def complete(self, amount: int) -> None:
        if type(amount) is not int:
            raise TypeError("amount must be an integer")
        if amount < 0:
            raise ValueError("amount cannot be negative")
        self.completed += amount


python = TaskSession("Python")
sql = TaskSession("SQL")
python.complete(3)
print(python.topic, python.completed)
print(sql.topic, sql.completed)

for amount in (-1, 2.5, True):
    try:
        python.complete(amount)
    except (TypeError, ValueError) as error:
        print(f"{amount} rejected: {error}. Total: {python.completed}")
```

### Output

```text
Python 3
SQL 0
-1 rejected: amount cannot be negative. Total: 3
2.5 rejected: amount must be an integer. Total: 3
True rejected: amount must be an integer. Total: 3
```

## Why it works

- `__init__` creates `completed` on `self`, so each session has its own number. The checks come before `+=`, and a rejected amount never reaches the total.

## Answers

1. **Class:** the definition of a type, here `TaskSession`.
2. **Instance:** one object of this type, with its own state, such as `python` or `sql`.
3. **Attribute:** a value that belongs to the object, such as `python.completed`.
4. **Method:** a function of the class that works on one instance. In `python.complete(3)`, `self` is `python`.
