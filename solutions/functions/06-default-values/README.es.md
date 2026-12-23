# Valores Predeterminados: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../functions/06-default-values/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [reminder.py](reminder.py).

```python
def build_reminder(task: str, priority: str = "normal", done: bool = False) -> str:
    status = "done" if done else "pending"
    return f"{task} | priority: {priority} | {status}"


def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


print(build_reminder("Study Python"))
print(build_reminder("Review functions", priority="high"))

first_tags = add_tag("python")
second_tags = add_tag("functions")
print(first_tags)
print(second_tags)
```

### Salida

```text
Study Python | priority: normal | pending
Review functions | priority: high | pending
['python']
['functions']
```

## Por qué funciona

- Las dos listas son independientes porque `tags = []` se ejecuta en el cuerpo, una vez por cada llamada sin lista.
- La comprobación es `is None` y no `if not tags`: una lista vacía enviada por quien llama debe usarse, no sustituirse.

## Respuestas

1. El parámetro `language` es opcional, y `"English"` es su valor cuando la llamada no envía uno.
2. Cuando la llamada no envía un argumento para ese parámetro.
3. Se usa el valor enviado, aunque sea `None`, `0` o un texto vacío.
4. Los argumentos posicionales llenan los parámetros de izquierda a derecha. Un parámetro posicional obligatorio después de uno opcional es un `SyntaxError`.
5. Una vez, cuando Python ejecuta la instrucción `def`, y no en cada llamada.
6. Todas las llamadas usan la única lista creada con la función, así que los elementos se acumulan.
7. `None` nunca cambia, y el cuerpo crea una lista nueva en cada llamada que la necesita.
8. No. Solo completa un argumento ausente. Un valor incorrecto se acepta, a menos que el cuerpo lo compruebe.
9. La anotación indica a personas y herramientas qué tipo se espera. El valor por defecto da un valor y hace opcional el argumento.
10. Un valor por defecto oculta una decisión. Si el valor es importante, como un importe a pagar, quien llama debe elegirlo.
