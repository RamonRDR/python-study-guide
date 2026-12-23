# Elegir la Colección Adecuada: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../collections/06-choosing-the-right-collection/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [collection_choice_practice.py](collection_choice_practice.py).

```python
visited_cities = ["Lisbon", "Quito", "Lisbon"]
screen_size = (1280, 720)
recipe = {"name": "tomato soup", "servings": 4}
allergens = {"nuts", "milk"}

print("Visits:", len(visited_cities))
print("Width:", screen_size[0])
print("Servings:", recipe["servings"])
print("Contains milk:", "milk" in allergens)
```

### Salida · collection_choice_practice.py

```text
Visits: 3
Width: 1280
Servings: 4
Contains milk: True
```

Archivo: [study_planner.py](study_planner.py).

```python
course = {"title": "Python basics", "level": "beginner"}
planned_topics = ["lists", "tuples", "dictionaries"]
checkpoint = (3, 45)
completed_topics = {"variables", "strings"}

planned_topics.append("sets")
completed_topics.add("strings")

print("Course:", course["title"])
print("Next topic:", planned_topics[0])
print("Planned topics:", planned_topics)
print("Checkpoint chapter:", checkpoint[0])
print("Checkpoint minutes:", checkpoint[1])
print("Strings completed:", "strings" in completed_topics)
print("Completed count:", len(completed_topics))
```

### Salida · study_planner.py

```text
Course: Python basics
Next topic: lists
Planned topics: ['lists', 'tuples', 'dictionaries', 'sets']
Checkpoint chapter: 3
Checkpoint minutes: 45
Strings completed: True
Completed count: 2
```

## Los diez escenarios

1. `list`: el orden importa y llegan libros nuevos.
2. `tuple`: dos valores con posición y significado fijos.
3. `dict`: cada ajuste se encuentra por su nombre.
4. `set`: cada nombre aparece una vez y la pregunta habitual es "¿está activado?".
5. `list`: conserva el orden y las notas repetidas. Una `tuple` también es correcta si los tres resultados nunca cambian.
6. `tuple`: siempre tres números, en el orden rojo, verde, azul.
7. `dict`: los campos tienen nombres.
8. `set`: la intersección es una operación de conjuntos.
9. `list`: se puede reordenar.
10. `tuple`: un par fijo, como en el escenario 2.

## Por qué funciona

- `visited_cities` es una lista porque el orden de los viajes importa y una ciudad puede repetirse.
- `screen_size` es una tupla porque el ancho y el alto siempre van juntos, en este orden.
- `recipe` es un diccionario porque cada valor tiene un nombre.
- `allergens` es un conjunto porque las únicas preguntas son "¿está?" y "¿cuáles son los distintos?".
- En el planificador, añadir `"strings"` otra vez no cambia el conjunto, así que el conteo sigue en 2.
