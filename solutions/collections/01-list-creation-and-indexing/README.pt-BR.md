# Criação, Indexação e Fatiamento de Listas: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../collections/01-list-creation-and-indexing/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [collection_inspector.py](collection_inspector.py).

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

### Saída · collection_inspector.py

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

Arquivo: [score_list.py](score_list.py).

```python
scores = [7, 9, 6, 10, 8]

print("First score:", scores[0])
print("Last score:", scores[-1])
print("Middle scores:", scores[1:4])
print("Lowest:", min(scores))
print("Highest:", max(scores))
print("Total:", sum(scores))
```

### Saída · score_list.py

```text
First score: 7
Last score: 8
Middle scores: [9, 6, 10]
Lowest: 6
Highest: 10
Total: 40
```

## Por que funciona

- Um índice devolve um item; uma fatia devolve uma nova lista, mesmo com um só item.
- `topics[1:4]` tem as posições 1, 2 e 3, porque o fim não é incluído.
- `topics[-2:]` começa dois itens antes do fim, então funciona para qualquer lista maior.
- O tipo da lista é `list`, e cada item mantém o próprio tipo.
