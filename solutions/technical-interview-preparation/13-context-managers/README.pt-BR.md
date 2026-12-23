# Gerenciadores de contexto: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/13-context-managers/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [failed_session.py](failed_session.py).

```python
from contextlib import contextmanager


@contextmanager
def managed_session(events: list[str], can_open: bool = True):
    if not can_open:
        raise ConnectionError("could not open")
    events.append("open")
    try:
        yield events
    finally:
        events.append("close")


def session_with_finally(events: list[str]) -> None:
    events.append("open")
    try:
        events.append("work")
    finally:
        events.append("close")


events: list[str] = []
try:
    with managed_session(events) as session:
        session.append("work")
        raise RuntimeError("failure in the body")
except RuntimeError as error:
    print("Propagated:", error)
print(events, "closed", events.count("close"), "time")

events = []
try:
    with managed_session(events, can_open=False):
        events.append("work")
except ConnectionError as error:
    print("Propagated:", error)
print(events)

events = []
session_with_finally(events)
print(events)
```

### Saída

```text
Propagated: failure in the body
['open', 'work', 'close'] closed 1 time
Propagated: could not open
[]
['open', 'work', 'close']
```

## Por que funciona

- A exceção entra no gerador no ponto do `yield`. `finally` registra `close` e não captura o erro, então ele segue para quem chamou.
- Quando a entrada falha, o corpo não é executado e o `finally` não foi alcançado, então não há `close`. Está certo: nada foi aberto. Se a entrada adquire dois recursos e o segundo falha, a própria entrada precisa liberar o primeiro.
- `try`/`finally` tem o mesmo efeito e basta para um só lugar. O gerenciador mantém a abertura e o fechamento juntos, e a próxima pessoa não consegue esquecer o segundo.
