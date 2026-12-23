# Attributes, Methods and Object Behavior: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/06-attributes-methods-and-object-behavior/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_groups.py](study_groups.py).

```python
class StudyGroup:
    category = "study"

    def __init__(self, label: str) -> None:
        if not isinstance(label, str) or not label.strip():
            raise ValueError("label must be a nonblank string")
        self.label = label
        self.members: list[str] = []

    def add(self, member: str) -> None:
        self.members.append(member)

    def __len__(self) -> int:
        return len(self.members)

    def __str__(self) -> str:
        return f"{self.label}: {len(self)}"

    def __repr__(self) -> str:
        return f"StudyGroup(label={self.label!r}, members={self.members!r})"


python, sql = StudyGroup("Python"), StudyGroup("SQL")
python.add("Mina")
print(len(python), len(sql))
print("Same members list:", python.members is sql.members)
print("Same category:", python.category is sql.category, "category" in vars(python))

for label in ("", "   "):
    try:
        StudyGroup(label)
    except ValueError as error:
        print(repr(label), "rejected:", error)

print(str(python))
print(repr(python))
```

### Output

```text
1 0
Same members list: False
Same category: True False
'' rejected: label must be a nonblank string
'   ' rejected: label must be a nonblank string
Python: 1
StudyGroup(label='Python', members=['Mina'])
```

## Why it works

- `self.members = []` runs once for each new group, so each one has its own list. `category` is written once, in the class. The instances do not keep it: `vars(python)` does not have the name, and Python finds it in the class.
- `str()` is for the person who uses the program: short and readable. `repr()` is for who investigates it: it shows the type and the complete state. In a list, Python uses `repr()` of each item.
