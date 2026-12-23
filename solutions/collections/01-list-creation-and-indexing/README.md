# List Creation, Indexing, and Slicing: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../collections/01-list-creation-and-indexing/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [collection_inspector.py](collection_inspector.py).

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

### Output · collection_inspector.py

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

File: [score_list.py](score_list.py).

```python
scores = [7, 9, 6, 10, 8]

print("First score:", scores[0])
print("Last score:", scores[-1])
print("Middle scores:", scores[1:4])
print("Lowest:", min(scores))
print("Highest:", max(scores))
print("Total:", sum(scores))
```

### Output · score_list.py

```text
First score: 7
Last score: 8
Middle scores: [9, 6, 10]
Lowest: 6
Highest: 10
Total: 40
```

## Why it works

- An index returns one item; a slice returns a new list, even with only one item.
- `topics[1:4]` has the positions 1, 2 and 3, because the end is not included.
- `topics[-2:]` starts two items before the end, so it works for any longer list.
- The type of the list is `list`, and each item keeps its own type.
