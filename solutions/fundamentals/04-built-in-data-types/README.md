# Built-in Data Types: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../fundamentals/04-built-in-data-types/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [chapter_status.py](chapter_status.py).

```python
guide_name = "Python Study Guide"
chapter_number = 4
estimated_minutes = 60.0
is_published = True
review_note = None

print("Guide:", guide_name)
print("Chapter:", chapter_number)
print("Estimated minutes:", estimated_minutes)
print("Published:", is_published)
print("Review note:", review_note)

chapter_number_text = "4"

print("Number result:", chapter_number + chapter_number)
print("Text result:", chapter_number_text + chapter_number_text)
```

### Output

```text
Guide: Python Study Guide
Chapter: 4
Estimated minutes: 60.0
Published: True
Review note: None
Number result: 8
Text result: 44
```

## Why it works

- The results are `8` and `44`. With two integers, `+` adds. With two texts, `+` joins them, one after the other.
- `4` and `"4"` look the same when printed, but they are different types. The quotation marks in the code make the difference.
- `60.0` is a `float` because of the decimal point, even though its value is whole.
- `None` says that there is no review note yet. It is not the text `"None"`, and it is not zero.
