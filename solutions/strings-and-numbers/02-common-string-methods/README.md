# Common String Methods: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../strings-and-numbers/02-common-string-methods/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [text_methods_practice.py](text_methods_practice.py).

```python
raw_text = "  Python,practice,python  "

print(f"Original: [{raw_text}]")

clean_text = raw_text.strip()
print("Clean:", clean_text)

lowercase_text = clean_text.lower()
print("Lowercase:", lowercase_text)
print("Python count:", lowercase_text.count("python"))

print("Replaced:", clean_text.replace(",", " | "))
print("Starts with Python:", clean_text.startswith("Python"))
print("Ends with python:", clean_text.endswith("python"))

parts = clean_text.split(",")
print("Parts:", parts)
print("Joined:", " -> ".join(parts))
```

### Output

```text
Original: [  Python,practice,python  ]
Clean: Python,practice,python
Lowercase: python,practice,python
Python count: 2
Replaced: Python | practice | python
Starts with Python: True
Ends with python: True
Parts: ['Python', 'practice', 'python']
Joined: Python -> practice -> python
```

## Why it works

- A string never changes. Each method returns a new text, so the results that are used again have their own names.
- The brackets make the outer spaces visible. Without them, the original and the clean text look the same.
- The count uses the lowercase version. In the clean text, `count("python")` finds only one, because `Python` has a capital letter.
- `split()` belongs to the text and `join()` belongs to the separator.
