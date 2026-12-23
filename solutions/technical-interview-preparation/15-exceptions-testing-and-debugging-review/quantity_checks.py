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
