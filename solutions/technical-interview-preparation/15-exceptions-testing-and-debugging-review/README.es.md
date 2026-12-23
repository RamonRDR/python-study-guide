# Repaso de excepciones, pruebas y depuración: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/15-exceptions-testing-and-debugging-review/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [quantity_checks.py](quantity_checks.py).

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

### Salida

```text
5 tests, all passed: True
```

## Qué prueba encuentra cada defecto

- **Devolver 0 para texto inválido:** `test_invalid_text_keeps_the_cause` falla, porque no aparece ninguna excepción.
- **Olvidar `from error`:** la misma prueba falla, porque `__cause__` es `None`.
- **`quantity <= 0` en lugar de `quantity < 0`:** solo falla `test_zero_is_the_limit`.
- **Quitar la comprobación de negativo:** solo falla `test_negative_is_rejected`.
- **Quitar la comprobación de texto:** falla `test_other_types_are_rejected`, porque `int(3)` funciona.

## Por qué funciona

- `" 12 "` es válido porque `int()` ignora los espacios alrededor del número. `"2.5"` es inválido porque `int()` no lee texto decimal.
- Las últimas líneas ejecutan las pruebas y muestran un resultado corto. En un proyecto, pon las pruebas en otro archivo y usa `python -m unittest`.
