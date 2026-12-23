# Variables and Naming: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../fundamentals/03-variables-and-naming/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_session.py](study_session.py).

```python
GUIDE_NAME = "Python Study Guide"

learner_name = input("What is your name? ")
study_topic = input("Which topic will you study? ")
practice_minutes = input("How many minutes will you practice? ")

print()
print("Guide:", GUIDE_NAME)
print("Learner:", learner_name)
print("Topic:", study_topic)
print("Minutes:", practice_minutes)

study_topic = "Review completed"
print("Updated topic:", study_topic)
```

### Example session

The text after each question was typed by the user.

```text
What is your name? Maya
Which topic will you study? Variables
How many minutes will you practice? 45

Guide: Python Study Guide
Learner: Maya
Topic: Variables
Minutes: 45
Updated topic: Review completed
```

## Why it works

- `GUIDE_NAME` uses capital letters because the program does not intend to change it. This is a convention: Python does not block a change.
- The second assignment to `study_topic` makes the name refer to a new value. The first `print()` already ran, so its line does not change.
- With `x` in place of `study_topic`, the program still works, but the reader must search for the assignment to discover what `x` means. A name helps people, not Python.
