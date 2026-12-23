# Classes e objetos: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/05-classes-and-objects/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [task_session.py](task_session.py).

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

### Saída

```text
Python 3
SQL 0
-1 rejected: amount cannot be negative. Total: 3
2.5 rejected: amount must be an integer. Total: 3
True rejected: amount must be an integer. Total: 3
```

## Por que funciona

- `__init__` cria `completed` em `self`, então cada sessão tem o próprio número. As verificações vêm antes de `+=`, e uma quantidade rejeitada nunca chega ao total.

## Respostas

1. **Classe:** a definição de um tipo, aqui `TaskSession`.
2. **Instância:** um objeto desse tipo, com o próprio estado, como `python` ou `sql`.
3. **Atributo:** um valor que pertence ao objeto, como `python.completed`.
4. **Método:** uma função da classe que trabalha em uma instância. Em `python.complete(3)`, `self` é `python`.
