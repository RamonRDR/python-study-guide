# Modifying Lists and Common List Methods: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../collections/02-modifying-lists-and-methods/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [learning_backlog.py](learning_backlog.py).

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

### Output

```text
Lists count: 1
Tuples index: 4
Removed: sets
Backlog: ['variables', 'strings', 'lists', 'tuples', 'dictionaries']
Copy: ['dictionaries', 'tuples', 'lists', 'strings', 'variables']
Original after the reversal: ['variables', 'strings', 'lists', 'tuples', 'dictionaries']
```

## The list after each step

- Replace: `["strings", "numeric tools", "lists"]`.
- Append, extend and insert: `["variables", "strings", "numeric tools", "lists", "tuples", "dictionaries", "sets"]`.
- Remove and pop: `["variables", "strings", "lists", "tuples", "dictionaries"]`.

## Why it works

- `append()` adds one item. `extend()` adds each item of another list. With `append(["dictionaries", "sets"])`, the list would have another list inside.
- `remove()` searches by value and returns `None`. `pop()` removes by position and returns the item, so it can be stored.
- `copy()` creates another list. With `backlog_copy = backlog`, the two names would refer to the same list, and both would appear reversed.
