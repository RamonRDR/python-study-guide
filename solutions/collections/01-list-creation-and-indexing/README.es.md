# Creación, Indexación y Slicing de Listas: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../collections/01-list-creation-and-indexing/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [collection_inspector.py](collection_inspector.py).

```python
topics = ["variables", "strings", "numbers", "lists", "tuples"]

print("Topics:", topics)
print("Length:", len(topics))
print("First:", topics[0])
print("Last:", topics[-1])
print("Middle three:", topics[1:4])
print("First three:", topics[:3])
print("Last two:", topics[-2:])
print("Every second:", topics[::2])
print("Contains lists:", "lists" in topics)
print("Collection type:", type(topics))
print("First item type:", type(topics[0]))
```

### Salida · collection_inspector.py

```text
Topics: ['variables', 'strings', 'numbers', 'lists', 'tuples']
Length: 5
First: variables
Last: tuples
Middle three: ['strings', 'numbers', 'lists']
First three: ['variables', 'strings', 'numbers']
Last two: ['lists', 'tuples']
Every second: ['variables', 'numbers', 'tuples']
Contains lists: True
Collection type: <class 'list'>
First item type: <class 'str'>
```

Archivo: [score_list.py](score_list.py).

```python
scores = [7, 9, 6, 10, 8]

print("First score:", scores[0])
print("Last score:", scores[-1])
print("Middle scores:", scores[1:4])
print("Lowest:", min(scores))
print("Highest:", max(scores))
print("Total:", sum(scores))
```

### Salida · score_list.py

```text
First score: 7
Last score: 8
Middle scores: [9, 6, 10]
Lowest: 6
Highest: 10
Total: 40
```

## Por qué funciona

- Un índice devuelve un elemento; un segmento devuelve una lista nueva, aunque tenga un solo elemento.
- `topics[1:4]` tiene las posiciones 1, 2 y 3, porque el final no se incluye.
- `topics[-2:]` empieza dos elementos antes del final, así que funciona para cualquier lista más larga.
- El tipo de la lista es `list`, y cada elemento conserva su propio tipo.
