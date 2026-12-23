# Modificando Listas e Métodos Comuns de Listas: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../collections/02-modifying-lists-and-methods/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [learning_backlog.py](learning_backlog.py).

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

### Saída

```text
Lists count: 1
Tuples index: 4
Removed: sets
Backlog: ['variables', 'strings', 'lists', 'tuples', 'dictionaries']
Copy: ['dictionaries', 'tuples', 'lists', 'strings', 'variables']
Original after the reversal: ['variables', 'strings', 'lists', 'tuples', 'dictionaries']
```

## A lista depois de cada passo

- Trocar: `["strings", "numeric tools", "lists"]`.
- Acrescentar, estender e inserir: `["variables", "strings", "numeric tools", "lists", "tuples", "dictionaries", "sets"]`.
- Remover e retirar o último: `["variables", "strings", "lists", "tuples", "dictionaries"]`.

## Por que funciona

- `append()` acrescenta um item. `extend()` acrescenta cada item de outra lista. Com `append(["dictionaries", "sets"])`, haveria uma lista dentro da lista.
- `remove()` procura pelo valor e devolve `None`. `pop()` remove pela posição e devolve o item, então dá para guardá-lo.
- `copy()` cria outra lista. Com `backlog_copy = backlog`, os dois nomes se refeririam à mesma lista, e ambos apareceriam invertidos.
