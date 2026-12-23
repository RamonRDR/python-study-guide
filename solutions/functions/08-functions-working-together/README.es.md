# Funciones Trabajando Juntas: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../functions/08-functions-working-together/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [reading_summary.py](reading_summary.py).

```python
def calculate_total_pages(chapters: list[int]) -> int:
    return sum(chapters)


def classify_reading(total_pages: int) -> str:
    if total_pages >= 100:
        return "long"
    return "short"


def build_reading_summary(book: str, chapters: list[int]) -> str:
    total_pages = calculate_total_pages(chapters)
    category = classify_reading(total_pages)
    return f"{book}: {total_pages} pages ({category})"


print(build_reading_summary("Python Notes", [35, 40, 45]))
```

### Salida

```text
Python Notes: 120 pages (long)
```

## Recorrido de las llamadas

- `build_reading_summary("Python Notes", [35, 40, 45])` empieza y llama a `calculate_total_pages([35, 40, 45])`, que devuelve `120`.
- Después llama a `classify_reading(120)`, que devuelve `"long"`.
- Construye el texto y lo devuelve. Solo entonces `print()` muestra el texto.

## Por qué funciona

- Cada función tiene un trabajo, así que puedes probar el límite de 100 sin un libro ni una lista.
- El total se calcula una vez y se usa dos veces.
