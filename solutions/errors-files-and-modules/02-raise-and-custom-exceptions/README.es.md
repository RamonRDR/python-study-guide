# Lanzar Excepciones y Crear Excepciones Personalizadas: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../errors-files-and-modules/02-raise-and-custom-exceptions/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [session_validator.py](session_validator.py).

```python
class StudySessionError(Exception):
    """Report invalid data of a study session."""


def parse_minutes(text: str) -> int:
    try:
        return int(text)
    except ValueError as error:
        raise StudySessionError("minutes must be an integer") from error


def validate_session(minutes: int, topic: str) -> tuple[int, str]:
    if minutes <= 0:
        raise ValueError("minutes must be greater than zero")
    if not topic.strip():
        raise StudySessionError("topic must not be empty")
    return minutes, topic


cases = [("30", "exceptions"), ("0", "exceptions"), ("30", "   "), ("half", "exceptions")]

for minutes_text, topic in cases:
    try:
        session = validate_session(parse_minutes(minutes_text), topic)
    except ValueError as error:
        print("Invalid value:", error)
    except StudySessionError as error:
        print("Invalid session:", error)
        print("  Original cause:", repr(error.__cause__))
    else:
        print("Valid session:", session)
```

### Salida

```text
Valid session: (30, 'exceptions')
Invalid value: minutes must be greater than zero
Invalid session: topic must not be empty
  Original cause: None
Invalid session: minutes must be an integer
  Original cause: ValueError("invalid literal for int() with base 10: 'half'")
```

## El camino de cada entrada

- `("30", "exceptions")`: convierte → valida → devuelve la tupla → `else`.
- `("0", "exceptions")`: convierte → `validate_session()` lanza `ValueError` → primer `except`.
- `("30", "   ")`: convierte → `validate_session()` lanza `StudySessionError` → segundo `except`.
- `("half", "exceptions")`: `int()` falla → la función auxiliar traduce el error → segundo `except`. `validate_session()` nunca se ejecuta.

## Por qué funciona

- `from error` conserva la excepción original en `__cause__`. Quien lee el mensaje ve la regla, y quien corrige el programa todavía ve la causa.
- `StudySessionError` hereda de `Exception`, no de `ValueError`. Por eso las dos cláusulas `except` nunca compiten.
- Reto adicional: traducir es una buena opción cuando el texto viene de fuera, porque quien llama trata un solo error del dominio y no necesita saber que se usa `int()`. Exponer `ValueError` es aceptable en una pequeña función interna. La elección define la frontera: después de ella, otro código depende de esa excepción.
