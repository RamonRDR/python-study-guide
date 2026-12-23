# Organizando Código com Imports, Módulos e Pacotes: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../errors-files-and-modules/05-imports-modules-and-packages/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [run_study_app.py](run_study_app.py).

```python
from study_app.formatting import format_result
from study_app.grading import classify_score


def main() -> None:
    results = {"imports": 91, "packages": 80, "relative imports": 67}
    for topic, score in results.items():
        print(format_result(topic, classify_score(score)))


if __name__ == "__main__":
    main()
```

### Saída · run_study_app.py

```text
imports: ready
packages: ready
relative imports: review
```

Arquivo: [study_app/__init__.py](study_app/__init__.py).

```python
"""Fictional study application."""
```

Arquivo: [study_app/grading.py](study_app/grading.py).

```python
READY_SCORE = 80


def classify_score(score: int) -> str:
    if score >= READY_SCORE:
        return "ready"
    return "review"
```

Arquivo: [study_app/formatting.py](study_app/formatting.py).

```python
def format_result(topic: str, status: str) -> str:
    return f"{topic}: {status}"
```

## Por que funciona

- Execute `python run_study_app.py` dentro da pasta que o contém. O Python acrescenta essa pasta ao caminho de importação, então encontra `study_app` sem mudanças em `sys.path`.
- Cada módulo tem uma responsabilidade. A regra da nota pode mudar sem tocar no formato do texto.

## Respostas

1. Só `study_app`. Você chega à função com `study_app.grading.classify_score`.
2. Só `classify_score` é criado no namespace local. `study_app` é carregado, mas o nome não fica disponível ali.
3. Primeiro `study_app/__init__.py`, depois `study_app/grading.py`, de cima para baixo. Uma segunda importação usa os módulos guardados em `sys.modules`.
4. O texto `"__main__"`.
5. Executado pelo caminho, o arquivo é `__main__` e não conhece o seu pacote, então `from .grading import ...` gera `ImportError`.
6. Quando você executa um módulo que pertence a um pacote e usa importações relativas, ou uma ferramenta do ambiente, como `python -m pip`.
7. A existência dele marca a pasta como um pacote regular. Código dentro dele é opcional.
