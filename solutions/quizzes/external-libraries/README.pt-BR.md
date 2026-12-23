# Bibliotecas Externas: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `dataframe-labeled-table`

Um DataFrame do pandas é uma tabela bidimensional com linhas e colunas rotuladas.

**Resposta:** verdadeiro

**Por quê:** Colunas diferentes podem ter dtypes diferentes; ambos os eixos têm rótulos.

**Aula:** [pandas: Trabalhando com Dados Tabulares](../../../external-libraries/01-pandas/README.pt-BR.md)

## `pandas-label-selection`

Preencha \_\_\_\_ com o acessor do pandas para seleção de linhas e colunas por rótulos. Digite só seu nome.

```python
import pandas as pd
table = pd.DataFrame({"amount": [10, 20]}, index=["x", "y"])
value = table.____["y", "amount"]
```

**Resposta:** `loc`

**Por quê:** loc usa rótulos de linhas e colunas, enquanto iloc usa posições.

**Aula:** [pandas: Trabalhando com Dados Tabulares](../../../external-libraries/01-pandas/README.pt-BR.md)

## `pandas-merge-cardinality`

Pedidos podem repetir customer\_id, mas clientes devem conter exatamente uma linha por chave. Qual validação de merge detecta chaves duplicadas à direita permitindo pedidos repetidos?

- validate="one\_to\_one"
- validate="one\_to\_many"
- validate="many\_to\_many"
- validate="many\_to\_one"

**Resposta:** validate="many\_to\_one"

**Por quê:** many\_to\_one permite chaves repetidas à esquerda e verifica unicidade à direita. Não garante correspondência para toda chave à esquerda.

**Aula:** [pandas: Trabalhando com Dados Tabulares](../../../external-libraries/01-pandas/README.pt-BR.md)

## `openpyxl-formula-not-engine`

Gravar fórmula SUM do Excel por openpyxl calcula automaticamente seu resultado atual em Python.

**Resposta:** falso

**Por quê:** openpyxl lê e grava fórmulas, mas não é motor de cálculo do Excel.

**Aula:** [openpyxl: Automatizando Workbooks do Excel](../../../external-libraries/02-openpyxl/README.pt-BR.md)

## `openpyxl-xlsx-format`

Qual extensão de workbook está entre os formatos Office Open XML suportados por openpyxl?

- xls
- xlsx
- xlsb
- csv

**Resposta:** xlsx

**Por quê:** xlsx é formato Office Open XML; xls legado e xlsb exigem outras ferramentas.

**Aula:** [openpyxl: Automatizando Workbooks do Excel](../../../external-libraries/02-openpyxl/README.pt-BR.md)

## `requests-explicit-timeout`

Requests não aplica timeout por padrão quando ele não é fornecido explicitamente.

**Resposta:** verdadeiro

**Por quê:** Forneça timeout adequado à operação para evitar esperas indefinidas por atividade de rede.

**Aula:** [requests: Consumindo APIs HTTP](../../../external-libraries/03-requests/README.pt-BR.md)

## `requests-json-not-success`

Um servidor responde HTTP 404 com corpo de erro JSON válido. response.json() funciona. O que se conclui?

- A requisição teve sucesso porque JSON foi interpretado.
- Verificar status HTTP separadamente.
- Um 404 não pode conter JSON.
- Parse JSON repete a requisição.

**Resposta:** Verificar status HTTP separadamente.

**Por quê:** Parse JSON e sucesso HTTP são verificações separadas. O 404 continua falha HTTP para uma requisição que exige sucesso.

**Aula:** [requests: Consumindo APIs HTTP](../../../external-libraries/03-requests/README.pt-BR.md)

## `pytest-collect-only`

Um job de CI está verde, mas um teste esperado parece ausente. Qual comando lista testes coletados sem executá-los?

- python -m pytest -q
- python -m pytest
- python -m pytest --collect-only
- python -m pytest -x

**Resposta:** python -m pytest --collect-only

**Por quê:** A opção --collect-only expõe a coleta sem executar os testes.

**Aula:** [pytest: Engenharia de Testes Automatizados](../../../external-libraries/04-pytest/README.pt-BR.md)
