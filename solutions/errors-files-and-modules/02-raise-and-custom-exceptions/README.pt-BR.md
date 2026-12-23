# Levantando Exceções e Criando Exceções Personalizadas: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../errors-files-and-modules/02-raise-and-custom-exceptions/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [session_validator.py](session_validator.py).

```python
class StudySessionError(Exception):
    """Report invalid data of a study session."""


def parse_minutes(text: str) -> int:
    try:
        return int(text)
    except ValueError as error:
        raise StudySessionError("minutes must be an integer") from error


def validate_session(minutes: int, topic: str) -> tuple[int, str]:
    if minutes <= 0:
        raise ValueError("minutes must be greater than zero")
    if not topic.strip():
        raise StudySessionError("topic must not be empty")
    return minutes, topic


cases = [("30", "exceptions"), ("0", "exceptions"), ("30", "   "), ("half", "exceptions")]

for minutes_text, topic in cases:
    try:
        session = validate_session(parse_minutes(minutes_text), topic)
    except ValueError as error:
        print("Invalid value:", error)
    except StudySessionError as error:
        print("Invalid session:", error)
        print("  Original cause:", repr(error.__cause__))
    else:
        print("Valid session:", session)
```

### Saída

```text
Valid session: (30, 'exceptions')
Invalid value: minutes must be greater than zero
Invalid session: topic must not be empty
  Original cause: None
Invalid session: minutes must be an integer
  Original cause: ValueError("invalid literal for int() with base 10: 'half'")
```

## O caminho de cada entrada

- `("30", "exceptions")`: converte → valida → devolve a tupla → `else`.
- `("0", "exceptions")`: converte → `validate_session()` lança `ValueError` → primeiro `except`.
- `("30", "   ")`: converte → `validate_session()` lança `StudySessionError` → segundo `except`.
- `("half", "exceptions")`: `int()` falha → a função auxiliar traduz o erro → segundo `except`. `validate_session()` nunca é executada.

## Por que funciona

- `from error` mantém a exceção original em `__cause__`. Quem lê a mensagem vê a regra, e quem corrige o programa ainda vê a causa.
- `StudySessionError` herda de `Exception`, não de `ValueError`. Por isso as duas cláusulas `except` nunca competem.
- Desafio extra: traduzir é uma boa escolha quando o texto vem de fora, porque quem chama trata um só erro do domínio e não precisa saber que `int()` é usado. Expor `ValueError` é aceitável em uma pequena função interna. A escolha define a fronteira: depois dela, outro código depende daquela exceção.
