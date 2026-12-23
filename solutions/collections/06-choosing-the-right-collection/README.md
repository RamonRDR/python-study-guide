# Choosing the Right Collection: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../collections/06-choosing-the-right-collection/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [collection_choice_practice.py](collection_choice_practice.py).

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

### Output · collection_choice_practice.py

```text
Visits: 3
Width: 1280
Servings: 4
Contains milk: True
```

File: [study_planner.py](study_planner.py).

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

### Output · study_planner.py

```text
Course: Python basics
Next topic: lists
Planned topics: ['lists', 'tuples', 'dictionaries', 'sets']
Checkpoint chapter: 3
Checkpoint minutes: 45
Strings completed: True
Completed count: 2
```

## The ten scenarios

1. `list`: the order matters and new books arrive.
2. `tuple`: two values with a fixed position and meaning.
3. `dict`: each setting is found by its name.
4. `set`: each name appears once and the usual question is "is it enabled?".
5. `list`: it keeps the order and the repeated scores. A `tuple` is also right if the three results never change.
6. `tuple`: always three numbers, in the order red, green, blue.
7. `dict`: the fields have names.
8. `set`: the intersection is a set operation.
9. `list`: it can be reordered.
10. `tuple`: a fixed pair, as in scenario 2.

## Why it works

- `visited_cities` is a list because the order of the trips matters and a city can repeat.
- `screen_size` is a tuple because width and height always come together, in this order.
- `recipe` is a dictionary because each value has a name.
- `allergens` is a set because the only questions are "is it there?" and "which are the distinct ones?".
- In the planner, adding `"strings"` again does not change the set, so the count stays at 2.
