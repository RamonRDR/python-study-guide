# Tuples and Immutability: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../collections/03-tuples-and-immutability/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [tuple_practice.py](tuple_practice.py).

```python
learning_record = ("collections", "tuples", 60, True)

print("Record:", learning_record)
print("Length:", len(learning_record))
print("First:", learning_record[0])
print("Last:", learning_record[-1])
print("Middle:", learning_record[1:3])
print("Contains tuples:", "tuples" in learning_record)

phase, topic, minutes, completed = learning_record
print("Phase:", phase)
print("Topic:", topic)
print("Minutes:", minutes)
print("Completed:", completed)

next_topic = ("dictionaries",)
print("Next:", next_topic)
print("Next type:", type(next_topic))

extended_record = learning_record + next_topic
print("Extended:", extended_record)
print("Original:", learning_record)
```

### Output

```text
Record: ('collections', 'tuples', 60, True)
Length: 4
First: collections
Last: True
Middle: ('tuples', 60)
Contains tuples: True
Phase: collections
Topic: tuples
Minutes: 60
Completed: True
Next: ('dictionaries',)
Next type: <class 'tuple'>
Extended: ('collections', 'tuples', 60, True, 'dictionaries')
Original: ('collections', 'tuples', 60, True)
```

## Why it works

- Unpacking needs one name for each item. With three names, Python raises `ValueError`.
- The comma creates the one-item tuple. `("dictionaries")` is only a text in parentheses.
- `+` creates a new tuple. The original cannot change.
