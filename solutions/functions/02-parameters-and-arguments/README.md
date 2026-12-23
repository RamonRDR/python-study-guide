# Parameters and Arguments: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../functions/02-parameters-and-arguments/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_card.py](study_card.py).

```python
def show_study_card(topic, minutes):
    print("Topic:", topic)
    print("Minutes:", minutes)


show_study_card("Python", 45)
show_study_card(topic="SQL", minutes=30)
```

### Output

```text
Topic: Python
Minutes: 45
Topic: SQL
Minutes: 30
```

## Answers

1. `name`.
2. `"Maya"`.
3. Yes. Each call binds the parameter again, as `topic` shows in the exercise.
4. The order: the first argument goes to the first parameter, the second to the second.
5. They show the meaning of each value in the call, and the order stops mattering.
6. No. `show_study_card(topic="SQL", 30)` is a `SyntaxError`.
7. Python raises `TypeError` and names the missing argument. The body does not run.
8. Python raises `TypeError`, for example in `show_study_card("SQL", topic="Python")`: got multiple values for the argument `topic`.
9. No. The value is passed, not the name of the variable.
10. Yes, any object can be an argument. The function receives the same list, so a change inside it is visible outside.
