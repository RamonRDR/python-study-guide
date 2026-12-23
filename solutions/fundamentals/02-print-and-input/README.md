# Output with `print()` and Input with `input()`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../fundamentals/02-print-and-input/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [learning_check_in.py](learning_check_in.py).

```python
learner_name = input("What is your name? ")
study_topic = input("Which Python topic do you want to study? ")
practice_minutes = input("How many minutes do you plan to practice? ")

print()
print("LEARNING CHECK-IN")
print("Name:", learner_name)
print("Topic:", study_topic)
print("Minutes:", practice_minutes)
print("Study", "Understand", "Practice", sep=" -> ")
print("Starting", end="...")
print("Ready!")
```

### Example session

The text after each question was typed by the user.

```text
What is your name? Maya
Which Python topic do you want to study? print()
How many minutes do you plan to practice? 30

LEARNING CHECK-IN
Name: Maya
Topic: print()
Minutes: 30
Study -> Understand -> Practice
Starting...Ready!
```

## Why it works

- `input()` shows the question, waits, and returns the typed text. The three answers are kept in variables because they are used later.
- `practice_minutes` is text, even when the user types only digits. That is enough here, because the program only displays it.
- `print()` without arguments prints only the end of a line, and so creates the blank line.
- `sep=" -> "` goes between the values. `end="..."` replaces the line break, so `Ready!` continues on the same line.
