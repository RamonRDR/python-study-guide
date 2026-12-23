# Closures e decorators: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/12-closures-and-decorators/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [decorated_calls.py](decorated_calls.py).

```python
from functools import wraps


def make_counter():
    count = 0

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


def record_calls(records: list[str]):
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            records.append(function.__name__)
            return function(*args, **kwargs)

        return wrapper

    return decorate


first, second = make_counter(), make_counter()
print("Counters:", first(), first(), second())

calls: list[str] = []


@record_calls(calls)
def divide(total: int, parts: int) -> float:
    """Divide a total into equal parts."""
    return total / parts


print("Positional:", divide(6, 3))
print("Keyword:", divide(total=6, parts=2))
print("Metadata:", divide.__name__, "|", divide.__doc__)
try:
    divide(1, 0)
except ZeroDivisionError as error:
    print("Exception:", error)
print("Calls:", calls)
```

### Saída

```text
Counters: 1 2 1
Positional: 2.0
Keyword: 3.0
Metadata: divide | Divide a total into equal parts.
Exception: division by zero
Calls: ['divide', 'divide', 'divide']
```

## Por que funciona

- Cada chamada de `make_counter()` cria outro `count`, então o segundo contador começa em 1.
- `*args, **kwargs` repassa as duas formas de chamada, e `return` devolve o resultado. Sem esse `return`, toda função decorada devolveria `None`.
- `wraps()` mantém o nome e a documentação. Sem ele, `divide.__name__` seria `wrapper`.

## Respostas

1. Se o wrapper capturasse a exceção, quem chama receberia `None` e continuaria com um valor errado, longe da causa. Quem escreveu `divide()` não pediu essa mudança. Uma exceção só deveria sumir quando tratá-la é o objetivo declarado do decorador.
