# Clases y objetos: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/05-classes-and-objects/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [task_session.py](task_session.py).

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

### Salida

```text
Python 3
SQL 0
-1 rejected: amount cannot be negative. Total: 3
2.5 rejected: amount must be an integer. Total: 3
True rejected: amount must be an integer. Total: 3
```

## Por qué funciona

- `__init__` crea `completed` en `self`, así que cada sesión tiene su propio número. Las comprobaciones van antes de `+=`, y una cantidad rechazada nunca llega al total.

## Respuestas

1. **Clase:** la definición de un tipo, aquí `TaskSession`.
2. **Instancia:** un objeto de ese tipo, con su propio estado, como `python` o `sql`.
3. **Atributo:** un valor que pertenece al objeto, como `python.completed`.
4. **Método:** una función de la clase que trabaja sobre una instancia. En `python.complete(3)`, `self` es `python`.
