# Python Fundamentals Review: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/03-python-fundamentals-review/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [tags.py](tags.py).

```python
def add_tag(tags: list[str], tag: str) -> list[str]:
    return [*tags, tag]


original = ["python"]
result = add_tag(original, "testing")
print(original, result)
print(add_tag([], "testing"))
print(add_tag(["python"], "python"))
```

### Output

```text
['python'] ['python', 'testing']
['testing']
['python', 'python']
```

## Why it works

- **Prediction for the original:** `['python', 'testing']` twice. `append()` changes the only list that exists, and the two names refer to it.
- `[*tags, tag]` creates another list, so `original` keeps one item.
- This contract allows duplicates, as the last line shows. To refuse them, return `tags.copy()` when `tag in tags`, and write the rule in the documentation.

## Answers

1. **LEGB:** Python looks for a name in the local scope, then in the enclosing functions, in the module and in the built-ins. It stops at the first one.
2. **Short circuit:** `a and b` does not evaluate `b` when `a` is false, and `a or b` does not evaluate it when `a` is true. For this reason `values and values[0]` is safe with an empty list.
3. **Equality and identity:** `==` compares values, and `is` asks if the two names refer to the same object. Two equal lists can be different objects.
4. **`is None`:** there is only one `None`, and a class can define its own `==`. `is` cannot be customized, so the answer is always right.
