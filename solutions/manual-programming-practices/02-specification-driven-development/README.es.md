# Desarrollo guiado por especificaciones: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../manual-programming-practices/02-specification-driven-development/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

Este ejemplo especifica `pages_per_day(total_pages, days)`. Tu función será otra: compara las partes de la especificación.

## Solución

Archivo: [pages_per_day.py](pages_per_day.py).

```python
def pages_per_day(total_pages: int, days: int) -> int:
    if type(total_pages) is not int or type(days) is not int:
        raise TypeError("both values must be integers")
    if total_pages < 0 or days < 1:
        raise ValueError("total_pages must be 0 or more and days must be 1 or more")
    return (total_pages + days - 1) // days


def outcome(total_pages: object, days: object) -> int | str:
    try:
        return pages_per_day(total_pages, days)
    except (TypeError, ValueError) as error:
        return type(error).__name__


criteria = [
    ((20, 7), 3),
    ((20, 5), 4),
    ((0, 5), 0),
    ((1, 1), 1),
    ((1, 30), 1),
    ((-1, 5), "ValueError"),
    ((20, 0), "ValueError"),
    (("20", 5), "TypeError"),
    ((20, 5.0), "TypeError"),
    ((20, True), "TypeError"),
    ((-1, "5"), "TypeError"),
]
for values, expected in criteria:
    assert outcome(*values) == expected, values
print(len(criteria), "criteria passed")
```

### Salida

```text
11 criteria passed
```

## Requisitos

- **R1:** devolver las páginas que hay que leer cada día para terminar un libro en los días indicados, redondeando hacia arriba.
- **R2:** aceptar solo `int`, y no `bool`. Cualquier otro tipo lanza `TypeError`.
- **R3:** `total_pages` es 0 o más, y `days` es 1 o más. En otro caso, lanzar `ValueError`. El error de tipo va primero.
- **Fuera del alcance:** días de descanso, fechas, páginas ya leídas y cualquier salida en pantalla.

## Criterios de aceptación

- **Normal:** (20, 7) da 3, y (20, 5) da 4.
- **Límite:** (0, 5) da 0, (1, 1) da 1 y (1, 30) da 1.
- **Valor inválido:** (-1, 5) y (20, 0) lanzan `ValueError`.
- **Tipo inválido:** ("20", 5), (20, 5.0), (20, True) y (-1, "5") lanzan `TypeError`.

## Por qué funciona

- Otra persona puede implementar esto sin preguntar nada. "Redondeando hacia arriba" es la decisión que una solicitud corta suele olvidar: con 20 páginas y 7 días, 2 páginas al día no terminarían el libro.
- **La solicitud de aceptar `"20"`:** primero pregunta el motivo. Si el texto viene de un formulario, conviértelo allí y mantén la función estricta. Si el contrato cambia de verdad, edita R2 y los criterios de tipo inválido, cambia las pruebas y observa que fallan, y solo entonces cambia el código.
