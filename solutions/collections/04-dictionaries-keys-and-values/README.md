# Dictionaries: Keys and Values: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../collections/04-dictionaries-keys-and-values/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [learning_record.py](learning_record.py).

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

### Output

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

## Why it works

- `record["city"]` would raise `KeyError`. `get()` returns the fallback and does not add the key.
- The same syntax changes a key that exists (`"level"`) and adds a new one (`"active"`).
- There are five entries at that moment: name, track, level, active and topics. The list counts as one value.
- The copy is shallow. Changing `"level"` affects only the copy, but both dictionaries share the same list: an `append()` in `record_copy["topics"]` would appear in both.
