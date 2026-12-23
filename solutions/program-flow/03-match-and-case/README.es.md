# `match` y `case`: Coincidencia de Patrones Estructurales: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../program-flow/03-match-and-case/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [event_match.py](event_match.py).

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

### Salida · event_match.py

```text
Move: 3 8
Valid option
```

Archivo: [request_match.py](request_match.py).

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

### Salida · request_match.py

```text
Small download
```

## Otros valores

- `("login", "Mina")` imprime `Login: Mina`, `("logout", "Mina")` imprime `Logout: Mina`, y `("unknown",)` imprime `Unknown event`.
- Con `"size_mb": 25`, la guarda es falsa y el segundo caso imprime `Large download`. Con `"action": "upload"`, solo coincide `_`.

## Por qué funciona

- Un texto como `"login"` debe ser igual. Un nombre como `name` acepta cualquier valor y lo guarda.
- La longitud también importa: `("move", 3)` no coincide con el tercer caso.
- Un patrón de mapeo acepta otras claves. Por eso `"file"` no necesita aparecer.
- Una descarga sin `size_mb` también imprime `Large download`. Si eso es incorrecto para tu programa, añade un caso para el tamaño ausente.
