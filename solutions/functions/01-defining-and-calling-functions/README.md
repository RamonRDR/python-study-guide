# Defining and Calling Functions: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../functions/01-defining-and-calling-functions/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_banner.py](study_banner.py).

```python
def show_study_banner():
    print("==========")
    print("STUDY TIME")
    print("==========")


print("Before")
show_study_banner()
print("After")
show_study_banner()
```

### Output

```text
Before
==========
STUDY TIME
==========
After
==========
STUDY TIME
==========
```

## Answers

1. The line `def show_study_banner():` and its three indented lines.
2. The two lines `show_study_banner()`, with parentheses and without indentation.
3. Once.
4. Twice.
5. Because each call executes the whole body again.
6. Only `Before` and `After` appear. Python still creates the function, but nobody executes its body.
7. Nothing is executed and there is no error: the name alone only refers to the function.
8. The `def` statement, the two `print()` calls outside the function and the two calls to the function.
9. The three indented `print()` calls.
