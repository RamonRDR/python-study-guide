# Object Identity, References and Copying: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/09-object-identity-references-and-copying/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [shared_steps.py](shared_steps.py).

```python
from copy import copy, deepcopy

steps = ["draft"]
original = {"today": steps, "tomorrow": steps}
shallow = copy(original)
deep = deepcopy(original)

print("Shallow, new dictionary:", shallow is not original)
print("Shallow, same list:", shallow["today"] is original["today"])
print("Deep, same list:", deep["today"] is original["today"])
print("Deep, one list in the two keys:", deep["today"] is deep["tomorrow"])

deep["today"].append("review")
print("Original after a change in deep:", original)
print("Deep:", deep)

shallow["today"].append("publish")
print("Original after a change in shallow:", original)
```

### Output

```text
Shallow, new dictionary: True
Shallow, same list: True
Deep, same list: False
Deep, one list in the two keys: True
Original after a change in deep: {'today': ['draft'], 'tomorrow': ['draft']}
Deep: {'today': ['draft', 'review'], 'tomorrow': ['draft', 'review']}
Original after a change in shallow: {'today': ['draft', 'publish'], 'tomorrow': ['draft', 'publish']}
```

## Why it works

- The shallow copy creates only the outer dictionary. Its keys lead to the same list, so a change appears in the original.
- The deep copy remembers which objects it already copied. The two keys shared one list in the original, and they share one new list in the copy: `review` appears in both.
- Choose by ownership. No copy when sharing is intentional, a shallow one when you only add or remove keys, and a deep one when you will change the lists inside.
