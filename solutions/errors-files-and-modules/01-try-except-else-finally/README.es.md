# Manejo de Excepciones con `try`, `except`, `else` y `finally`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../errors-files-and-modules/01-try-except-else-finally/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [score_parser.py](score_parser.py).

```python
def parse_score(text: str) -> int | None:
    try:
        score = int(text)
    except ValueError:
        return None
    else:
        return score
    finally:
        print(f"Checked: {text!r}")


for text in ["85", "ninety", " 70 "]:
    score = parse_score(text)
    if score is None:
        print("Invalid score")
    else:
        print("Score:", score)
```

### Salida

```text
Checked: '85'
Score: 85
Checked: 'ninety'
Invalid score
Checked: ' 70 '
Score: 70
```

## Los caminos posibles

- Texto válido: `try` → `else` → `finally` → la función devuelve el número.
- Texto inválido: `try` se detiene en `int()` → `except` → `finally` → la función devuelve `None`.
- Otro error, como `TypeError` con una lista: `try` → `finally` → el error continúa hacia quien llamó.

## Por qué funciona

- `finally` se ejecuta antes de que el valor salga de la función, así que `Checked` aparece antes del resultado, en los dos caminos.
- Quien llama comprueba `is None`. Con `if not score`, la nota válida 0 se trataría como inválida.
- Extensión: en el diseño final, quita el `print()` de `finally`. No hay ningún recurso que liberar, y una función que convierte no debería escribir en la pantalla. Reserva `finally` para trabajos como cerrar una conexión.
