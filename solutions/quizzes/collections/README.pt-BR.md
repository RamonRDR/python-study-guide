# Coleções: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `list-slice-last-two`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print([10, 20, 30, 40][-2:])
```

**Resposta, a saída exata:**

```text
[30, 40]
```

**Por quê:** O limite final omitido vai até o fim; -2 começa no penúltimo item.

**Aula:** [Criação, indexação e fatiamento de listas](../../../collections/01-list-creation-and-indexing/README.pt-BR.md)

## `list-stored-item-type`

Em \["tea", 7, False\], o índice 1 retorna um inteiro, não uma string.

**Resposta:** verdadeiro

**Por quê:** Uma lista retorna o item armazenado com seu próprio tipo; a posição 1 contém 7.

**Aula:** [Criação, indexação e fatiamento de listas](../../../collections/01-list-creation-and-indexing/README.pt-BR.md)

## `list-add-one`

Complete \_\_\_\_ com o método de lista que adiciona um valor ao final. Digite somente o nome do método.

```python
tasks = ["read"]
tasks.____("review")
```

**Resposta:** `append`

**Por quê:** append adiciona um item à lista existente.

**Aula:** [Modificando listas e métodos comuns](../../../collections/02-modifying-lists-and-methods/README.pt-BR.md)

## `list-extend-not-nest`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
values = [1]
values.extend([2, 3])
print(values)
```

**Resposta, a saída exata:**

```text
[1, 2, 3]
```

**Por quê:** extend adiciona cada item da segunda lista, não a lista inteira como um item.

**Aula:** [Modificando listas e métodos comuns](../../../collections/02-modifying-lists-and-methods/README.pt-BR.md)

## `list-pop-result`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
values = [4, 6, 9]
removed = values.pop()
print(removed)
print(values)
```

**Resposta, a saída exata:**

```text
9
[4, 6]
```

**Por quê:** pop() remove e retorna 9; 4 e 6 permanecem.

**Aula:** [Modificando listas e métodos comuns](../../../collections/02-modifying-lists-and-methods/README.pt-BR.md)

## `shallow-list-copy-nested`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
original = [[1]]
copied = original.copy()
copied[0].append(2)
copied.append([3])
print(original)
print(copied)
```

**Resposta, a saída exata:**

```text
[[1, 2]]
[[1, 2], [3]]
```

**Por quê:** copy cria uma lista externa separada, mas compartilha a interna. O append interno afeta ambas; o externo afeta apenas copied.

**Aula:** [Modificando listas e métodos comuns](../../../collections/02-modifying-lists-and-methods/README.pt-BR.md)

## `singleton-tuple-comma`

Qual expressão cria uma tupla contendo exatamente um inteiro 7?

- \[7\]
- (7)
- (7,)
- {7}

**Resposta:** (7,)

**Por quê:** A vírgula cria a tupla de um item; parênteses sozinhos agrupam a expressão.

**Aula:** [Tuplas e imutabilidade](../../../collections/03-tuples-and-immutability/README.pt-BR.md)

## `tuple-nested-mutability`

Uma tupla pode conter uma lista cujo conteúdo pode mudar sem substituir uma posição da tupla.

**Resposta:** verdadeiro

**Por quê:** A imutabilidade da tupla protege suas referências, não todo objeto alcançado por elas.

**Aula:** [Tuplas e imutabilidade](../../../collections/03-tuples-and-immutability/README.pt-BR.md)

## `dictionary-fallback`

Complete apenas o nome do método \_\_\_\_ para que a chave notebook ausente produza 0, uma chave existente produza sua quantidade armazenada e stock não seja alterado. Digite somente o nome do método, sem espaços.

```python
stock = {"pen": 3}
quantity = stock.____("notebook", 0)
```

**Resposta:** `get`

**Por quê:** dict.get(key, fallback) retorna o valor armazenado quando a chave existe e o valor alternativo quando está ausente, sem inserir ou remover uma entrada.

**Aula:** [Dicionários: chaves e valores](../../../collections/04-dictionaries-keys-and-values/README.pt-BR.md)

## `dictionary-membership-keys`

Em um dicionário, value in data verifica valores armazenados por padrão.

**Resposta:** falso

**Por quê:** Pertencimento em dicionário verifica chaves por padrão, não valores.

**Aula:** [Dicionários: chaves e valores](../../../collections/04-dictionaries-keys-and-values/README.pt-BR.md)

## `dictionary-none-versus-absent`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
data = {"note": None}
print(data.get("note"), data.get("tag"))
print("note" in data, "tag" in data)
```

**Resposta, a saída exata:**

```text
None None
True False
```

**Por quê:** get retorna None tanto para None armazenado quanto para chave ausente. Pertencimento distingue sua presença.

**Aula:** [Dicionários: chaves e valores](../../../collections/04-dictionaries-keys-and-values/README.pt-BR.md)

## `empty-braces-not-set`

A expressão {} cria um conjunto vazio.

**Resposta:** falso

**Por quê:** Chaves vazias criam um dicionário; set() cria um conjunto vazio.

**Aula:** [Conjuntos e valores únicos](../../../collections/05-sets-and-unique-values/README.pt-BR.md)

## `set-directional-difference`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
a = {1, 2, 4}
b = {2, 5}
print(len(a - b), len(b - a), len(a ^ b))
```

**Resposta, a saída exata:**

```text
2 1 3
```

**Por quê:** A - B mantém 1 e 4; B - A mantém 5. Seus tamanhos são 2 e 1; a diferença simétrica contém três membros.

**Aula:** [Conjuntos e valores únicos](../../../collections/05-sets-and-unique-values/README.pt-BR.md)

## `set-shared-members`

Substitua \_\_\_\_ pelo método de conjunto que retorna apenas membros compartilhados pelos dois conjuntos. Digite somente seu nome.

```python
common = {1, 2}.____({2, 3})
```

**Resposta:** `intersection`

**Por quê:** intersection retorna membros nas duas entradas.

**Aula:** [Conjuntos e valores únicos](../../../collections/05-sets-and-unique-values/README.pt-BR.md)

## `collection-keyed-quantities`

Um catálogo armazena uma quantidade atual por código de produto e atualiza quantidades pelo código. Qual coleção modela isso diretamente?

- tuple
- dict
- set
- list

**Resposta:** dict

**Por quê:** Um dict associa chaves significativas únicas a valores, ao contrário de coleções posicionais e conjuntos.

**Aula:** [Escolhendo a coleção certa](../../../collections/06-choosing-the-right-collection/README.pt-BR.md)

## `collection-membership`

Você precisa representar rótulos distintos de temas de estudo. Duplicatas e ordem posicional não importam; pertinência é a operação central. Qual coleção expressa isso mais diretamente?

- list
- tuple
- dict
- set

**Resposta:** set

**Por quê:** Um set representa membros distintos sem indexação posicional. Listas e tuplas modelam sequências posicionais, enquanto dicionários modelam relações chave-valor.

**Aula:** [Escolhendo a coleção certa](../../../collections/06-choosing-the-right-collection/README.pt-BR.md)
