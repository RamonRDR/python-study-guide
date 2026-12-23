# Revisão de exceções, testes e debugging: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/15-exceptions-testing-and-debugging-review/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [quantity_checks.py](quantity_checks.py).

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

### Saída

```text
5 tests, all passed: True
```

## Qual teste encontra cada defeito

- **Devolver 0 para texto inválido:** `test_invalid_text_keeps_the_cause` falha, porque nenhuma exceção aparece.
- **Esquecer `from error`:** o mesmo teste falha, porque `__cause__` é `None`.
- **`quantity <= 0` no lugar de `quantity < 0`:** só `test_zero_is_the_limit` falha.
- **Remover a verificação de negativo:** só `test_negative_is_rejected` falha.
- **Remover a verificação de texto:** `test_other_types_are_rejected` falha, porque `int(3)` funciona.

## Por que funciona

- `" 12 "` é válido porque `int()` ignora espaços em volta do número. `"2.5"` é inválido porque `int()` não lê texto decimal.
- As últimas linhas executam os testes e mostram um resultado curto. Em um projeto, ponha os testes em outro arquivo e use `python -m unittest`.
