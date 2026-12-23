# Alcance: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../functions/04-scope/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [trace_scope.py](trace_scope.py).

```python
language = "Python"


def describe_topic(topic):
    label = f"{language}: {topic}"
    return label


result = describe_topic("scope")
print(result)
```

### Salida

```text
Python: scope
```

## Respuestas

1. `language`, `describe_topic` y `result`.
2. `topic`, que es un parámetro, y `label`.
3. Porque solo lee el nombre. Python no encuentra `language` entre los nombres locales y continúa la búsqueda en el módulo.
4. `return` entrega el valor a quien llama, que lo guarda en `result`. El nombre `label` solo existe durante la llamada: `print(label)` fuera lanza `NameError`.
5. Una asignación hace que `language` sea local en toda la función. Si está antes de la f-string, la función usa el valor local y el módulo conserva `"Python"`. Si está después, leer el nombre primero lanza `UnboundLocalError`.
