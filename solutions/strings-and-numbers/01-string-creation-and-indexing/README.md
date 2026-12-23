# String Creation and Indexing: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../strings-and-numbers/01-string-creation-and-indexing/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [text_inspector.py](text_inspector.py).

```python
text = "Python practice"

print("Text:", text)
print("Length:", len(text))
print("First:", text[0])
print("Last:", text[-1])
print("First six:", text[:6])
print("Second word:", text[7:])
print("Every second:", text[::2])
print("Indexed type:", type(text[0]))
```

### Output · text_inspector.py

```text
Text: Python practice
Length: 15
First: P
Last: e
First six: Python
Second word: practice
Every second: Pto rcie
Indexed type: <class 'str'>
```

File: [stretch_code.py](stretch_code.py).

```python
code = "AB-2048"

prefix = code[:2]
separator = code[2]
number_text = code[3:]

print("Prefix:", prefix)
print("Separator:", separator)
print("Number text:", number_text)
```

### Output · stretch_code.py

```text
Prefix: AB
Separator: -
Number text: 2048
```

## Why it works

- The first index is `0`, and `-1` is always the last item, whatever the length.
- The end of a slice is not included: `text[:6]` has the positions 0 to 5. The space is in position 6, so the second word starts at 7.
- Python has no separate type for one character: `text[0]` is a `str` with length 1.
- In the stretch goal, the fixed positions work only because the code always has two letters and a hyphen.
