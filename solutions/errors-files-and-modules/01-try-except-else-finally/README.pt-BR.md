# Tratando Exceções com `try`, `except`, `else` e `finally`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../errors-files-and-modules/01-try-except-else-finally/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [score_parser.py](score_parser.py).

```python
def parse_score(text: str) -> int | None:
    try:
        score = int(text)
    except ValueError:
        return None
    else:
        return score
    finally:
        print(f"Checked: {text!r}")


for text in ["85", "ninety", " 70 "]:
    score = parse_score(text)
    if score is None:
        print("Invalid score")
    else:
        print("Score:", score)
```

### Saída

```text
Checked: '85'
Score: 85
Checked: 'ninety'
Invalid score
Checked: ' 70 '
Score: 70
```

## Os caminhos possíveis

- Texto válido: `try` → `else` → `finally` → a função devolve o número.
- Texto inválido: `try` para em `int()` → `except` → `finally` → a função devolve `None`.
- Outro erro, como `TypeError` com uma lista: `try` → `finally` → o erro segue para quem chamou.

## Por que funciona

- `finally` é executado antes de o valor sair da função, então `Checked` aparece antes do resultado, nos dois caminhos.
- Quem chama testa `is None`. Com `if not score`, a nota válida 0 seria tratada como inválida.
- Extensão: no design final, tire o `print()` do `finally`. Não há recurso para liberar, e uma função que converte não deveria escrever na tela. Guarde o `finally` para trabalhos como fechar uma conexão.
