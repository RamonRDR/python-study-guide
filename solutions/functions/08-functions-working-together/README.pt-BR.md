# Funções Trabalhando Juntas: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../functions/08-functions-working-together/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [reading_summary.py](reading_summary.py).

```python
def calculate_total_pages(chapters: list[int]) -> int:
    return sum(chapters)


def classify_reading(total_pages: int) -> str:
    if total_pages >= 100:
        return "long"
    return "short"


def build_reading_summary(book: str, chapters: list[int]) -> str:
    total_pages = calculate_total_pages(chapters)
    category = classify_reading(total_pages)
    return f"{book}: {total_pages} pages ({category})"


print(build_reading_summary("Python Notes", [35, 40, 45]))
```

### Saída

```text
Python Notes: 120 pages (long)
```

## Percurso das chamadas

- `build_reading_summary("Python Notes", [35, 40, 45])` começa e chama `calculate_total_pages([35, 40, 45])`, que devolve `120`.
- Depois ela chama `classify_reading(120)`, que devolve `"long"`.
- Ela monta o texto e o devolve. Só então `print()` mostra o texto.

## Por que funciona

- Cada função tem um trabalho, então dá para testar o limite de 100 sem um livro ou uma lista.
- O total é calculado uma vez e usado duas vezes.
