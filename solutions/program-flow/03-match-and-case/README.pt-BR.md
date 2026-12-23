# `match` e `case`: Correspondência de Padrões Estruturais: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../program-flow/03-match-and-case/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [event_match.py](event_match.py).

```python
event = ("move", 3, 8)

match event:
    case ("login", name):
        print("Login:", name)
    case ("logout", name):
        print("Logout:", name)
    case ("move", x, y):
        print("Move:", x, y)
    case _:
        print("Unknown event")

option = 2

match option:
    case 1 | 2 | 3:
        print("Valid option")
    case _:
        print("Invalid option")
```

### Saída · event_match.py

```text
Move: 3 8
Valid option
```

Arquivo: [request_match.py](request_match.py).

```python
request = {
    "action": "download",
    "file": "guide.pdf",
    "size_mb": 8,
}

match request:
    case {"action": "download", "size_mb": size_mb} if size_mb <= 10:
        print("Small download")
    case {"action": "download"}:
        print("Large download")
    case _:
        print("Other action")
```

### Saída · request_match.py

```text
Small download
```

## Outros valores

- `("login", "Mina")` imprime `Login: Mina`, `("logout", "Mina")` imprime `Logout: Mina`, e `("unknown",)` imprime `Unknown event`.
- Com `"size_mb": 25`, a guarda é falsa e o segundo caso imprime `Large download`. Com `"action": "upload"`, só `_` corresponde.

## Por que funciona

- Um texto como `"login"` precisa ser igual. Um nome como `name` aceita qualquer valor e o guarda.
- O tamanho também importa: `("move", 3)` não corresponde ao terceiro caso.
- Um padrão de mapeamento aceita outras chaves. Por isso `"file"` não precisa aparecer.
- Um download sem `size_mb` também imprime `Large download`. Se isso estiver errado para o seu programa, crie um caso para o tamanho ausente.
