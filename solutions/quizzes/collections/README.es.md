# Colecciones: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `list-slice-last-two`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print([10, 20, 30, 40][-2:])
```

**Respuesta, la salida exacta:**

```text
[30, 40]
```

**Por qué:** El límite final omitido llega al final; -2 empieza en el penúltimo elemento.

**Lección:** [Creación, indexación y slicing de listas](../../../collections/01-list-creation-and-indexing/README.es.md)

## `list-stored-item-type`

En \["tea", 7, False\], el índice 1 devuelve un entero, no una cadena.

**Respuesta:** verdadero

**Por qué:** Una lista devuelve el elemento almacenado con su propio tipo; la posición 1 contiene 7.

**Lección:** [Creación, indexación y slicing de listas](../../../collections/01-list-creation-and-indexing/README.es.md)

## `list-add-one`

Completa \_\_\_\_ con el método de lista que añade un valor al final. Introduce solo el nombre del método.

```python
tasks = ["read"]
tasks.____("review")
```

**Respuesta:** `append`

**Por qué:** append añade un elemento a la lista existente.

**Lección:** [Modificar listas y métodos comunes](../../../collections/02-modifying-lists-and-methods/README.es.md)

## `list-extend-not-nest`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
values = [1]
values.extend([2, 3])
print(values)
```

**Respuesta, la salida exacta:**

```text
[1, 2, 3]
```

**Por qué:** extend añade cada elemento de la segunda lista, no la lista completa como un elemento.

**Lección:** [Modificar listas y métodos comunes](../../../collections/02-modifying-lists-and-methods/README.es.md)

## `list-pop-result`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
values = [4, 6, 9]
removed = values.pop()
print(removed)
print(values)
```

**Respuesta, la salida exacta:**

```text
9
[4, 6]
```

**Por qué:** pop() elimina y devuelve 9; quedan 4 y 6.

**Lección:** [Modificar listas y métodos comunes](../../../collections/02-modifying-lists-and-methods/README.es.md)

## `shallow-list-copy-nested`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
original = [[1]]
copied = original.copy()
copied[0].append(2)
copied.append([3])
print(original)
print(copied)
```

**Respuesta, la salida exacta:**

```text
[[1, 2]]
[[1, 2], [3]]
```

**Por qué:** copy crea una lista externa separada, pero comparte la interna. El append interno afecta a ambas; el externo solo a copied.

**Lección:** [Modificar listas y métodos comunes](../../../collections/02-modifying-lists-and-methods/README.es.md)

## `singleton-tuple-comma`

¿Qué expresión crea una tupla con exactamente un entero 7?

- \[7\]
- (7)
- (7,)
- {7}

**Respuesta:** (7,)

**Por qué:** La coma crea la tupla de un elemento; los paréntesis solos agrupan la expresión.

**Lección:** [Tuplas e inmutabilidad](../../../collections/03-tuples-and-immutability/README.es.md)

## `tuple-nested-mutability`

Una tupla puede contener una lista cuyo contenido puede cambiar sin reemplazar una posición de la tupla.

**Respuesta:** verdadero

**Por qué:** La inmutabilidad de la tupla protege sus referencias, no todo objeto alcanzado por ellas.

**Lección:** [Tuplas e inmutabilidad](../../../collections/03-tuples-and-immutability/README.es.md)

## `dictionary-fallback`

Completa solo el nombre del método \_\_\_\_ para que la clave notebook ausente produzca 0, una clave existente produzca su cantidad almacenada y stock no se modifique. Introduce únicamente el nombre del método, sin espacios.

```python
stock = {"pen": 3}
quantity = stock.____("notebook", 0)
```

**Respuesta:** `get`

**Por qué:** dict.get(key, fallback) devuelve el valor almacenado cuando la clave existe y el valor alternativo cuando está ausente, sin insertar ni eliminar una entrada.

**Lección:** [Diccionarios: claves y valores](../../../collections/04-dictionaries-keys-and-values/README.es.md)

## `dictionary-membership-keys`

En un diccionario, value in data comprueba valores almacenados por defecto.

**Respuesta:** falso

**Por qué:** La pertenencia en un diccionario comprueba claves por defecto, no valores.

**Lección:** [Diccionarios: claves y valores](../../../collections/04-dictionaries-keys-and-values/README.es.md)

## `dictionary-none-versus-absent`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
data = {"note": None}
print(data.get("note"), data.get("tag"))
print("note" in data, "tag" in data)
```

**Respuesta, la salida exacta:**

```text
None None
True False
```

**Por qué:** get devuelve None tanto para un None almacenado como para una clave ausente. La pertenencia distingue su presencia.

**Lección:** [Diccionarios: claves y valores](../../../collections/04-dictionaries-keys-and-values/README.es.md)

## `empty-braces-not-set`

La expresión {} crea un conjunto vacío.

**Respuesta:** falso

**Por qué:** Las llaves vacías crean un diccionario; set() crea un conjunto vacío.

**Lección:** [Conjuntos y valores únicos](../../../collections/05-sets-and-unique-values/README.es.md)

## `set-directional-difference`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
a = {1, 2, 4}
b = {2, 5}
print(len(a - b), len(b - a), len(a ^ b))
```

**Respuesta, la salida exacta:**

```text
2 1 3
```

**Por qué:** A - B conserva 1 y 4; B - A conserva 5. Sus longitudes son 2 y 1; la diferencia simétrica contiene tres miembros.

**Lección:** [Conjuntos y valores únicos](../../../collections/05-sets-and-unique-values/README.es.md)

## `set-shared-members`

Sustituye \_\_\_\_ por el método de conjunto que devuelve solo miembros compartidos por ambos conjuntos. Introduce solo su nombre.

```python
common = {1, 2}.____({2, 3})
```

**Respuesta:** `intersection`

**Por qué:** intersection devuelve miembros de ambas entradas.

**Lección:** [Conjuntos y valores únicos](../../../collections/05-sets-and-unique-values/README.es.md)

## `collection-keyed-quantities`

Un catálogo almacena una cantidad actual por código de producto y actualiza cantidades por código. ¿Qué colección modela esto directamente?

- tuple
- dict
- set
- list

**Respuesta:** dict

**Por qué:** Un dict asocia claves significativas únicas con valores, a diferencia de colecciones posicionales y conjuntos.

**Lección:** [Elegir la colección adecuada](../../../collections/06-choosing-the-right-collection/README.es.md)

## `collection-membership`

Necesitas representar etiquetas distintas de temas de estudio. Los duplicados y el orden posicional no importan; la pertenencia es la operación central. ¿Qué colección expresa esto más directamente?

- list
- tuple
- dict
- set

**Respuesta:** set

**Por qué:** Un set representa miembros distintos sin indexación posicional. Las listas y tuplas modelan secuencias posicionales, mientras los diccionarios modelan relaciones clave-valor.

**Lección:** [Elegir la colección adecuada](../../../collections/06-choosing-the-right-collection/README.es.md)
