# Escolhendo a Coleção Certa: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../collections/06-choosing-the-right-collection/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [collection_choice_practice.py](collection_choice_practice.py).

```python
visited_cities = ["Lisbon", "Quito", "Lisbon"]
screen_size = (1280, 720)
recipe = {"name": "tomato soup", "servings": 4}
allergens = {"nuts", "milk"}

print("Visits:", len(visited_cities))
print("Width:", screen_size[0])
print("Servings:", recipe["servings"])
print("Contains milk:", "milk" in allergens)
```

### Saída · collection_choice_practice.py

```text
Visits: 3
Width: 1280
Servings: 4
Contains milk: True
```

Arquivo: [study_planner.py](study_planner.py).

```python
course = {"title": "Python basics", "level": "beginner"}
planned_topics = ["lists", "tuples", "dictionaries"]
checkpoint = (3, 45)
completed_topics = {"variables", "strings"}

planned_topics.append("sets")
completed_topics.add("strings")

print("Course:", course["title"])
print("Next topic:", planned_topics[0])
print("Planned topics:", planned_topics)
print("Checkpoint chapter:", checkpoint[0])
print("Checkpoint minutes:", checkpoint[1])
print("Strings completed:", "strings" in completed_topics)
print("Completed count:", len(completed_topics))
```

### Saída · study_planner.py

```text
Course: Python basics
Next topic: lists
Planned topics: ['lists', 'tuples', 'dictionaries', 'sets']
Checkpoint chapter: 3
Checkpoint minutes: 45
Strings completed: True
Completed count: 2
```

## Os dez cenários

1. `list`: a ordem importa e chegam livros novos.
2. `tuple`: dois valores com posição e significado fixos.
3. `dict`: cada configuração é encontrada pelo nome.
4. `set`: cada nome aparece uma vez e a pergunta comum é "está ativado?".
5. `list`: mantém a ordem e as notas repetidas. Uma `tuple` também está certa se os três resultados nunca mudam.
6. `tuple`: sempre três números, na ordem vermelho, verde, azul.
7. `dict`: os campos têm nomes.
8. `set`: a interseção é uma operação de conjuntos.
9. `list`: pode ser reordenada.
10. `tuple`: um par fixo, como no cenário 2.

## Por que funciona

- `visited_cities` é uma lista porque a ordem das viagens importa e uma cidade pode se repetir.
- `screen_size` é uma tupla porque largura e altura sempre vêm juntas, nesta ordem.
- `recipe` é um dicionário porque cada valor tem um nome.
- `allergens` é um conjunto porque as únicas perguntas são "está lá?" e "quais são os distintos?".
- No planejador, acrescentar `"strings"` de novo não muda o conjunto, então a contagem continua em 2.
