# `*args` e `**kwargs`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../functions/07-args-and-kwargs/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [order_summary.py](order_summary.py).

```python
def summarize_order(order_id, *items, **details):
    print("Order:", order_id)

    for item in items:
        print(item)

    for name, value in details.items():
        print(f"{name}: {value}")


summarize_order("A-104", "notebook", "pen", priority="normal", channel="online")
```

### Saída

```text
Order: A-104
notebook
pen
priority: normal
channel: online
```

## Por que funciona

- O primeiro argumento posicional vai para `order_id`. Os outros posicionais vão para a tupla `items`.
- Os argumentos nomeados vão para o dicionário `details`, na ordem da chamada.
- Com só `summarize_order("A-105")`, a tupla e o dicionário ficam vazios, e os dois laços não fazem nada.
