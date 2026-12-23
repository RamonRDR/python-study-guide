# Repaso de fundamentos de Python: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/03-python-fundamentals-review/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [tags.py](tags.py).

```python
def add_tag(tags: list[str], tag: str) -> list[str]:
    return [*tags, tag]


original = ["python"]
result = add_tag(original, "testing")
print(original, result)
print(add_tag([], "testing"))
print(add_tag(["python"], "python"))
```

### Salida

```text
['python'] ['python', 'testing']
['testing']
['python', 'python']
```

## Por qué funciona

- **Predicción para el original:** `['python', 'testing']` dos veces. `append()` cambia la única lista que existe, y los dos nombres se refieren a ella.
- `[*tags, tag]` crea otra lista, así que `original` sigue con un elemento.
- Este contrato permite duplicados, como muestra la última línea. Para rechazarlos, devuelve `tags.copy()` cuando `tag in tags`, y escribe la regla en la documentación.

## Respuestas

1. **LEGB:** Python busca un nombre en el ámbito local, después en las funciones externas, en el módulo y en los nombres integrados. Se detiene en el primero.
2. **Cortocircuito:** `a and b` no evalúa `b` cuando `a` es falso, y `a or b` no lo evalúa cuando `a` es verdadero. Por eso `values and values[0]` es seguro con una lista vacía.
3. **Igualdad e identidad:** `==` compara valores, e `is` pregunta si los dos nombres se refieren al mismo objeto. Dos listas iguales pueden ser objetos diferentes.
4. **`is None`:** solo existe un `None`, y una clase puede definir su propio `==`. `is` no se puede personalizar, así que la respuesta siempre es correcta.
