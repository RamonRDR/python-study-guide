# Atributos, métodos y comportamiento de objetos: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/06-attributes-methods-and-object-behavior/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_groups.py](study_groups.py).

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

### Salida

```text
1 0
Same members list: False
Same category: True False
'' rejected: label must be a nonblank string
'   ' rejected: label must be a nonblank string
Python: 1
StudyGroup(label='Python', members=['Mina'])
```

## Por qué funciona

- `self.members = []` se ejecuta una vez para cada grupo nuevo, así que cada uno tiene su propia lista. `category` se escribe una vez, en la clase. Las instancias no la guardan: `vars(python)` no tiene el nombre, y Python lo encuentra en la clase.
- `str()` es para quien usa el programa: corto y legible. `repr()` es para quien lo investiga: muestra el tipo y el estado completo. En una lista, Python usa el `repr()` de cada elemento.
