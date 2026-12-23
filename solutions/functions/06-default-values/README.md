# Default Values: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../functions/06-default-values/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [reminder.py](reminder.py).

```python
def build_reminder(task: str, priority: str = "normal", done: bool = False) -> str:
    status = "done" if done else "pending"
    return f"{task} | priority: {priority} | {status}"


def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


print(build_reminder("Study Python"))
print(build_reminder("Review functions", priority="high"))

first_tags = add_tag("python")
second_tags = add_tag("functions")
print(first_tags)
print(second_tags)
```

### Output

```text
Study Python | priority: normal | pending
Review functions | priority: high | pending
['python']
['functions']
```

## Why it works

- The two lists are separate because `tags = []` runs in the body, once for each call without a list.
- The check is `is None` and not `if not tags`: an empty list sent by the caller must be used, not replaced.

## Answers

1. The parameter `language` is optional, and `"English"` is its value when the call does not send one.
2. When the call does not send an argument for that parameter.
3. The sent value is used, even if it is `None`, `0` or an empty text.
4. Positional arguments fill the parameters from left to right. A required positional parameter after an optional one is a `SyntaxError`.
5. Once, when Python executes the `def` statement, and not in each call.
6. All the calls use the single list created with the function, so the items accumulate.
7. `None` never changes, and the body creates a new list in each call that needs one.
8. No. It only fills a missing argument. A wrong value is accepted unless the body checks it.
9. The hint tells people and tools which type is expected. The default gives a value and makes the argument optional.
10. A default hides a decision. If the value is important, such as an amount to pay, the caller must choose it.
