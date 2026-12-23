# Opening Files Safely with `open()` and `with`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../errors-files-and-modules/03-open-and-with/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_notes.py](study_notes.py).

```python
topics = ["exceptions", "files", "context managers"]
file_name = "study_notes.txt"

# "w" creates the file, or empties an old one, so every run starts equal.
with open(file_name, "w", encoding="utf-8") as notes:
    for topic in topics:
        notes.write(topic + "\n")

# "a" keeps the three topics and writes after them.
with open(file_name, "a", encoding="utf-8") as notes:
    notes.write("encodings\n")

with open(file_name, "r", encoding="utf-8") as notes:
    for line in notes:
        print(line.rstrip("\n"))
```

### Output

```text
exceptions
files
context managers
encodings
```

## Why it works

- `write()` does not add a line break, so the program adds `\n`.
- Each line read from the file keeps its `\n`, and `print()` adds another. `rstrip("\n")` removes only the first one and keeps spaces that belong to the topic.
- `with` closes the file at the end of each block, also when an error occurs.

## Answers

1. `open()` would raise `FileExistsError` and the old file would not change. The mode `"x"` is good when replacing would be a mistake.
2. `FileNotFoundError`, which is a type of `OSError`.
3. `read()` puts the whole content in memory at once. The loop keeps only one line at a time.
