# Atributos, métodos e comportamento de objetos: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/06-attributes-methods-and-object-behavior/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_groups.py](study_groups.py).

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

### Saída

```text
1 0
Same members list: False
Same category: True False
'' rejected: label must be a nonblank string
'   ' rejected: label must be a nonblank string
Python: 1
StudyGroup(label='Python', members=['Mina'])
```

## Por que funciona

- `self.members = []` é executado uma vez para cada novo grupo, então cada um tem a própria lista. `category` é escrita uma vez, na classe. As instâncias não a guardam: `vars(python)` não tem o nome, e o Python o encontra na classe.
- `str()` é para quem usa o programa: curto e legível. `repr()` é para quem investiga: mostra o tipo e o estado completo. Em uma lista, o Python usa o `repr()` de cada item.
