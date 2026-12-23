# Collections: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `list-slice-last-two`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print([10, 20, 30, 40][-2:])
```

**Answer, the exact output:**

```text
[30, 40]
```

**Why:** The omitted stop extends to the end; -2 starts at the second-last item.

**Lesson:** [List creation, indexing, and slicing](../../../collections/01-list-creation-and-indexing/README.md)

## `list-stored-item-type`

In \["tea", 7, False\], index 1 returns an integer, not a string.

**Answer:** true

**Why:** A list returns the stored item with its own type; position 1 holds 7.

**Lesson:** [List creation, indexing, and slicing](../../../collections/01-list-creation-and-indexing/README.md)

## `list-add-one`

Complete \_\_\_\_ with the list method that adds one value to its end. Enter only the method name.

```python
tasks = ["read"]
tasks.____("review")
```

**Answer:** `append`

**Why:** append adds one item to the existing list.

**Lesson:** [Modifying lists and common list methods](../../../collections/02-modifying-lists-and-methods/README.md)

## `list-extend-not-nest`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
values = [1]
values.extend([2, 3])
print(values)
```

**Answer, the exact output:**

```text
[1, 2, 3]
```

**Why:** extend adds each item from the second list, not the whole list as one item.

**Lesson:** [Modifying lists and common list methods](../../../collections/02-modifying-lists-and-methods/README.md)

## `list-pop-result`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
values = [4, 6, 9]
removed = values.pop()
print(removed)
print(values)
```

**Answer, the exact output:**

```text
9
[4, 6]
```

**Why:** pop() removes and returns 9; 4 and 6 remain.

**Lesson:** [Modifying lists and common list methods](../../../collections/02-modifying-lists-and-methods/README.md)

## `shallow-list-copy-nested`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
original = [[1]]
copied = original.copy()
copied[0].append(2)
copied.append([3])
print(original)
print(copied)
```

**Answer, the exact output:**

```text
[[1, 2]]
[[1, 2], [3]]
```

**Why:** copy creates a separate outer list but shares the inner list. The inner append affects both; the outer append affects only copied.

**Lesson:** [Modifying lists and common list methods](../../../collections/02-modifying-lists-and-methods/README.md)

## `singleton-tuple-comma`

Which expression creates a tuple containing exactly one integer 7?

- \[7\]
- (7)
- (7,)
- {7}

**Answer:** (7,)

**Why:** The comma creates the singleton tuple; parentheses alone group the expression.

**Lesson:** [Tuples and immutability](../../../collections/03-tuples-and-immutability/README.md)

## `tuple-nested-mutability`

A tuple may contain a list whose contents can change without replacing a tuple position.

**Answer:** true

**Why:** Tuple immutability protects its references, not every object reached through them.

**Lesson:** [Tuples and immutability](../../../collections/03-tuples-and-immutability/README.md)

## `dictionary-fallback`

Complete only the method name \_\_\_\_ so a missing notebook key yields 0, an existing key yields its stored quantity, and stock is not modified. Enter the method name alone, with no spaces.

```python
stock = {"pen": 3}
quantity = stock.____("notebook", 0)
```

**Answer:** `get`

**Why:** dict.get(key, fallback) returns the stored value when the key exists and the fallback when it is absent, without inserting or removing an entry.

**Lesson:** [Dictionaries: keys and values](../../../collections/04-dictionaries-keys-and-values/README.md)

## `dictionary-membership-keys`

For a dictionary, value in data checks stored values by default.

**Answer:** false

**Why:** Dictionary membership checks keys by default, not values.

**Lesson:** [Dictionaries: keys and values](../../../collections/04-dictionaries-keys-and-values/README.md)

## `dictionary-none-versus-absent`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
data = {"note": None}
print(data.get("note"), data.get("tag"))
print("note" in data, "tag" in data)
```

**Answer, the exact output:**

```text
None None
True False
```

**Why:** get returns None for both a stored None and a missing key. Membership distinguishes their presence.

**Lesson:** [Dictionaries: keys and values](../../../collections/04-dictionaries-keys-and-values/README.md)

## `empty-braces-not-set`

The expression {} creates an empty set.

**Answer:** false

**Why:** Empty braces create a dictionary; set() creates an empty set.

**Lesson:** [Sets and unique values](../../../collections/05-sets-and-unique-values/README.md)

## `set-directional-difference`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
a = {1, 2, 4}
b = {2, 5}
print(len(a - b), len(b - a), len(a ^ b))
```

**Answer, the exact output:**

```text
2 1 3
```

**Why:** A - B keeps 1 and 4; B - A keeps 5. Their lengths are 2 and 1; the symmetric difference contains three members.

**Lesson:** [Sets and unique values](../../../collections/05-sets-and-unique-values/README.md)

## `set-shared-members`

Replace \_\_\_\_ with the set method returning only members shared by both sets. Enter only its name.

```python
common = {1, 2}.____({2, 3})
```

**Answer:** `intersection`

**Why:** intersection returns the members in both inputs.

**Lesson:** [Sets and unique values](../../../collections/05-sets-and-unique-values/README.md)

## `collection-keyed-quantities`

A catalog stores one current quantity per product code and updates quantities by code. Which collection directly models this?

- tuple
- dict
- set
- list

**Answer:** dict

**Why:** A dict maps meaningful unique keys to values, unlike positional collections and sets.

**Lesson:** [Choosing the right collection](../../../collections/06-choosing-the-right-collection/README.md)

## `collection-membership`

You need to represent distinct study-topic labels. Duplicates and positional order do not matter; membership is the central operation. Which collection most directly expresses this?

- list
- tuple
- dict
- set

**Answer:** set

**Why:** A set represents distinct members without positional indexing. Lists and tuples model positional sequences, while dictionaries model key-value mappings.

**Lesson:** [Choosing the right collection](../../../collections/06-choosing-the-right-collection/README.md)
