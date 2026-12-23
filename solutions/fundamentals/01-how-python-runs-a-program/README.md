# How Python Runs a Program: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../fundamentals/01-how-python-runs-a-program/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [first_steps.py](first_steps.py).

```python
print("Python is running.")
print("I wrote this program.")
print("I changed the program.")
print("I ran it from the terminal.")
```

### Output

```text
Python is running.
I wrote this program.
I changed the program.
I ran it from the terminal.
```

## The deliberate error

- In steps 6 and 7, the last line is `print("I ran it from the terminal.)`, without the final quotation mark. Python reports something like `File "first_steps.py", line 4` and `SyntaxError: unterminated string literal (detected at line 4)`. The exact words can change between Python versions.
- Read it in this order: the file name (`first_steps.py`), the line number (4), the error type (`SyntaxError`) and the message, which says that a text started and did not end.

## Why it works

- Python runs the lines from top to bottom, so the output has the same order as the file.
- The new third line appears only after you save and run again: Python reads the saved file, not the text in the editor.
- With the syntax error, no line is printed, not even the first three. Python checks the whole file before it runs the first instruction.
