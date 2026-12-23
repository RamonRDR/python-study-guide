# Exceptions, Testing and Debugging Review: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/15-exceptions-testing-and-debugging-review/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [quantity_checks.py](quantity_checks.py).

```python
import unittest


class InvalidQuantity(ValueError):
    """A quantity does not meet the input contract."""


def parse_quantity(text: str) -> int:
    if not isinstance(text, str):
        raise InvalidQuantity("quantity must be text")
    try:
        quantity = int(text)
    except ValueError as error:
        raise InvalidQuantity("quantity must be an integer") from error
    if quantity < 0:
        raise InvalidQuantity("quantity cannot be negative")
    return quantity


class ParseQuantityTests(unittest.TestCase):
    def test_valid_text(self) -> None:
        self.assertEqual(parse_quantity(" 12 "), 12)

    def test_zero_is_the_limit(self) -> None:
        self.assertEqual(parse_quantity("0"), 0)

    def test_negative_is_rejected(self) -> None:
        with self.assertRaises(InvalidQuantity):
            parse_quantity("-1")

    def test_invalid_text_keeps_the_cause(self) -> None:
        for text in ("unknown", "", "2.5"):
            with self.subTest(text=text):
                with self.assertRaises(InvalidQuantity) as caught:
                    parse_quantity(text)
                self.assertIsInstance(caught.exception.__cause__, ValueError)

    def test_other_types_are_rejected(self) -> None:
        with self.assertRaises(InvalidQuantity):
            parse_quantity(3)


suite = unittest.defaultTestLoader.loadTestsFromTestCase(ParseQuantityTests)
result = unittest.TestResult()
suite.run(result)
print(result.testsRun, "tests, all passed:", result.wasSuccessful())
```

### Output

```text
5 tests, all passed: True
```

## Which test finds each defect

- **Return 0 for invalid text:** `test_invalid_text_keeps_the_cause` fails, because no exception appears.
- **Forget `from error`:** the same test fails, because `__cause__` is `None`.
- **`quantity <= 0` in place of `quantity < 0`:** only `test_zero_is_the_limit` fails.
- **Remove the negative check:** only `test_negative_is_rejected` fails.
- **Remove the text check:** `test_other_types_are_rejected` fails, because `int(3)` works.

## Why it works

- `" 12 "` is valid because `int()` ignores spaces around the number. `"2.5"` is invalid because `int()` does not read decimal text.
- The last lines run the tests and show a short result. In a project, put the tests in another file and use `python -m unittest`.
