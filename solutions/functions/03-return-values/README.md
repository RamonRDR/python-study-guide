# Return Values: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../functions/03-return-values/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [temperature_category.py](temperature_category.py).

```python
def classify_temperature(temperature):
    if temperature >= 30:
        return "hot"
    if temperature >= 18:
        return "mild"
    return "cold"


first_category = classify_temperature(34)
second_category = classify_temperature(22)
third_category = classify_temperature(10)

print(first_category)
print(second_category)
print(third_category)
```

### Output

```text
hot
mild
cold
```

## Why it works

- `return` ends the function, so the second `if` runs only for values below 30. It does not need to repeat `temperature < 30`.
- The order matters. With the test for 18 first, the value 34 would be classified as mild.
- The function returns and does not print. The caller stores each result and decides what to do with it.
- Test the limits too: 30 is hot, 18 is mild and 17.9 is cold.
