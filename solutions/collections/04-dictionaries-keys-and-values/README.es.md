# Diccionarios: Claves y Valores: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../collections/04-dictionaries-keys-and-values/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [learning_record.py](learning_record.py).

```python
record = {
    "name": "Mina",
    "track": "Python",
    "level": "beginner",
}

print("Name:", record["name"])
print("City:", record.get("city", "not provided"))

record["level"] = "intermediate"
record["active"] = True
record["topics"] = ["lists", "tuples"]
record["topics"].append("dictionaries")
print("Entries:", len(record))
print("Has track:", "track" in record)

removed_active = record.pop("active")
print("Removed active:", removed_active)
print("Keys:", list(record.keys()))
print("Values:", list(record.values()))

record_copy = record.copy()
record_copy["level"] = "advanced"
print("Original:", record)
print("Copy:", record_copy)
```

### Salida

```text
Name: Mina
City: not provided
Entries: 5
Has track: True
Removed active: True
Keys: ['name', 'track', 'level', 'topics']
Values: ['Mina', 'Python', 'intermediate', ['lists', 'tuples', 'dictionaries']]
Original: {'name': 'Mina', 'track': 'Python', 'level': 'intermediate', 'topics': ['lists', 'tuples', 'dictionaries']}
Copy: {'name': 'Mina', 'track': 'Python', 'level': 'advanced', 'topics': ['lists', 'tuples', 'dictionaries']}
```

## Por qué funciona

- `record["city"]` lanzaría `KeyError`. `get()` devuelve el valor alternativo y no añade la clave.
- La misma sintaxis cambia una clave que existe (`"level"`) y añade una nueva (`"active"`).
- Hay cinco entradas en ese momento: name, track, level, active y topics. La lista cuenta como un valor.
- La copia es superficial. Cambiar `"level"` afecta solo a la copia, pero los dos diccionarios comparten la misma lista: un `append()` en `record_copy["topics"]` aparecería en los dos.
