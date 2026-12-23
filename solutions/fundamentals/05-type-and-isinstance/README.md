# `type()` and `isinstance()`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../fundamentals/05-type-and-isinstance/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [value_inspector.py](value_inspector.py).

```python
guide_name = "Python Study Guide"
chapter_number = 5
completion_rate = 0.75
is_published = True
review_note = None

print(guide_name, type(guide_name))
print(chapter_number, type(chapter_number))
print(completion_rate, type(completion_rate))
print(is_published, type(is_published))
print(review_note, type(review_note))

print("guide_name is str:", isinstance(guide_name, str))
print("chapter_number is a number:", isinstance(chapter_number, (int, float)))
print("completion_rate is a number:", isinstance(completion_rate, (int, float)))

print("Exact type of is_published:", type(is_published))
print("is_published belongs to int:", isinstance(is_published, int))
```

### Output

```text
Python Study Guide <class 'str'>
5 <class 'int'>
0.75 <class 'float'>
True <class 'bool'>
None <class 'NoneType'>
guide_name is str: True
chapter_number is a number: True
completion_rate is a number: True
Exact type of is_published: <class 'bool'>
is_published belongs to int: True
```

## Why it works

- `type()` answers "what is the exact type?". For `is_published`, it is `bool`.
- `isinstance()` answers "does it belong to this type or to one derived from it?". In Python, `bool` derives from `int`, so the answer is `True`.
- The two results are not contradictory because they answer different questions.
- The tuple `(int, float)` means "one of these types", so it accepts both `5` and `0.75`. It would also accept `True`, for the reason above.
