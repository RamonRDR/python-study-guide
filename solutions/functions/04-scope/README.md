# Scope: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../functions/04-scope/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [trace_scope.py](trace_scope.py).

```python
language = "Python"


def describe_topic(topic):
    label = f"{language}: {topic}"
    return label


result = describe_topic("scope")
print(result)
```

### Output

```text
Python: scope
```

## Answers

1. `language`, `describe_topic` and `result`.
2. `topic`, which is a parameter, and `label`.
3. Because it only reads the name. Python does not find `language` among the local names and continues the search in the module.
4. `return` gives the value to the caller, which stores it in `result`. The name `label` exists only during the call: `print(label)` outside raises `NameError`.
5. An assignment makes `language` local in the whole function. If it comes before the f-string, the function uses the local value and the module keeps `"Python"`. If it comes after, reading the name first raises `UnboundLocalError`.
