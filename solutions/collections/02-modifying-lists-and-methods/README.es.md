# Modificar Listas y Métodos Comunes de Listas: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../collections/02-modifying-lists-and-methods/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [learning_backlog.py](learning_backlog.py).

```python
backlog = ["strings", "numbers", "lists"]

backlog[1] = "numeric tools"
backlog.append("tuples")
backlog.extend(["dictionaries", "sets"])
backlog.insert(0, "variables")

print("Lists count:", backlog.count("lists"))
print("Tuples index:", backlog.index("tuples"))

backlog.remove("numeric tools")
removed_topic = backlog.pop()
print("Removed:", removed_topic)
print("Backlog:", backlog)

backlog_copy = backlog.copy()
backlog_copy.reverse()
print("Copy:", backlog_copy)
print("Original after the reversal:", backlog)
```

### Salida

```text
Lists count: 1
Tuples index: 4
Removed: sets
Backlog: ['variables', 'strings', 'lists', 'tuples', 'dictionaries']
Copy: ['dictionaries', 'tuples', 'lists', 'strings', 'variables']
Original after the reversal: ['variables', 'strings', 'lists', 'tuples', 'dictionaries']
```

## La lista después de cada paso

- Sustituir: `["strings", "numeric tools", "lists"]`.
- Añadir, extender e insertar: `["variables", "strings", "numeric tools", "lists", "tuples", "dictionaries", "sets"]`.
- Eliminar y sacar el último: `["variables", "strings", "lists", "tuples", "dictionaries"]`.

## Por qué funciona

- `append()` añade un elemento. `extend()` añade cada elemento de otra lista. Con `append(["dictionaries", "sets"])`, habría una lista dentro de la lista.
- `remove()` busca por valor y devuelve `None`. `pop()` elimina por posición y devuelve el elemento, así que se puede guardar.
- `copy()` crea otra lista. Con `backlog_copy = backlog`, los dos nombres se referirían a la misma lista, y ambos aparecerían invertidos.
