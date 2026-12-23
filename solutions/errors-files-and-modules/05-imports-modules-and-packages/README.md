# Organizing Code with Imports, Modules, and Packages: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../errors-files-and-modules/05-imports-modules-and-packages/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [run_study_app.py](run_study_app.py).

```python
from study_app.formatting import format_result
from study_app.grading import classify_score


def main() -> None:
    results = {"imports": 91, "packages": 80, "relative imports": 67}
    for topic, score in results.items():
        print(format_result(topic, classify_score(score)))


if __name__ == "__main__":
    main()
```

### Output · run_study_app.py

```text
imports: ready
packages: ready
relative imports: review
```

File: [study_app/__init__.py](study_app/__init__.py).

```python
"""Fictional study application."""
```

File: [study_app/grading.py](study_app/grading.py).

```python
READY_SCORE = 80


def classify_score(score: int) -> str:
    if score >= READY_SCORE:
        return "ready"
    return "review"
```

File: [study_app/formatting.py](study_app/formatting.py).

```python
def format_result(topic: str, status: str) -> str:
    return f"{topic}: {status}"
```

## Why it works

- Run `python run_study_app.py` inside the folder that contains it. Python adds that folder to the import path, so it finds `study_app` without changes in `sys.path`.
- Each module has one responsibility. The rule of the score can change without touching the text format.

## Answers

1. Only `study_app`. You reach the function with `study_app.grading.classify_score`.
2. Only `classify_score` is created in the local namespace. `study_app` is loaded, but the name is not available there.
3. First `study_app/__init__.py`, then `study_app/grading.py`, from top to bottom. A second import uses the modules kept in `sys.modules`.
4. The text `"__main__"`.
5. Executed by path, the file is `__main__` and does not know its package, so `from .grading import ...` raises `ImportError`.
6. When you execute a module that belongs to a package and uses relative imports, or a tool of the environment, such as `python -m pip`.
7. Its existence marks the folder as a regular package. Code in it is optional.
