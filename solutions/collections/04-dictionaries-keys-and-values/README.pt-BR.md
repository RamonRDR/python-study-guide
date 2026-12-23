# Dicionários: Chaves e Valores: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../collections/04-dictionaries-keys-and-values/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [learning_record.py](learning_record.py).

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

### Saída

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

## Por que funciona

- `record["city"]` geraria `KeyError`. `get()` devolve o valor alternativo e não acrescenta a chave.
- A mesma sintaxe muda uma chave que existe (`"level"`) e acrescenta uma nova (`"active"`).
- Há cinco entradas naquele momento: name, track, level, active e topics. A lista conta como um valor.
- A cópia é rasa. Mudar `"level"` afeta só a cópia, mas os dois dicionários compartilham a mesma lista: um `append()` em `record_copy["topics"]` apareceria nos dois.
