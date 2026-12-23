# `*args` y `**kwargs`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../functions/07-args-and-kwargs/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [order_summary.py](order_summary.py).

```python
def summarize_order(order_id, *items, **details):
    print("Order:", order_id)

    for item in items:
        print(item)

    for name, value in details.items():
        print(f"{name}: {value}")


summarize_order("A-104", "notebook", "pen", priority="normal", channel="online")
```

### Salida

```text
Order: A-104
notebook
pen
priority: normal
channel: online
```

## Por qué funciona

- El primer argumento posicional va a `order_id`. Los demás posicionales van a la tupla `items`.
- Los argumentos con nombre van al diccionario `details`, en el orden de la llamada.
- Con solo `summarize_order("A-105")`, la tupla y el diccionario quedan vacíos, y los dos bucles no hacen nada.
