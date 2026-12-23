# Trabalhando com TXT, CSV e JSON: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../errors-files-and-modules/04-txt-csv-and-json/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_export.py](study_export.py).

```python
import csv
import json

FIELDS = ["topic", "score", "complete"]
BOOLEAN_TEXT = {"True": True, "False": False}

records = [
    {"topic": "files", "score": 92, "complete": True},
    {"topic": "programação, parte 1", "score": 80, "complete": True},
    {"topic": "imports", "score": 65, "complete": False},
]


def convert_row(row: dict[str, str]) -> dict[str, str | int | bool]:
    if row["complete"] not in BOOLEAN_TEXT:
        raise ValueError(f"unexpected boolean text: {row['complete']!r}")
    return {
        "topic": row["topic"],
        "score": int(row["score"]),
        "complete": BOOLEAN_TEXT[row["complete"]],
    }


with open("study.csv", "w", encoding="utf-8", newline="") as csv_file:
    writer = csv.DictWriter(csv_file, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(records)

with open("study.csv", "r", encoding="utf-8", newline="") as csv_file:
    converted = [convert_row(row) for row in csv.DictReader(csv_file)]

with open("study.json", "w", encoding="utf-8") as json_file:
    json.dump(converted, json_file, ensure_ascii=False, indent=2)

with open("study.json", "r", encoding="utf-8") as json_file:
    loaded = json.load(json_file)

print("Same data:", loaded == records)
for record in loaded:
    if record["score"] >= 80:
        print(record["topic"])
```

### Saída

```text
Same data: True
files
programação, parte 1
```

## Por que funciona

- O programa grava `True` no CSV como texto. O mapeamento aceita só os dois textos conhecidos, e qualquer outro para o programa com um erro claro.
- O JSON mantém números e booleanos, então `json.load()` não precisa de conversão. A comparação mostra que nada se perdeu.

## Respostas

1. O módulo `csv` grava os próprios fins de linha. Sem `newline=""`, o Windows acrescentaria outro caractere e poderiam surgir linhas em branco.
2. O CSV não tem tipos: todo valor lido é texto. `"92" >= 80` geraria `TypeError`.
3. Qualquer texto não vazio é verdadeiro, então `bool("False")` é `True`.
4. `json.JSONDecodeError`, que é um tipo de `ValueError`.
5. Ele cortaria a nota em cada vírgula, também dentro das aspas. O segundo tópico do exemplo mostra o problema.
6. `DictReader` e `json.load()` fazem o parsing: transformam texto em uma estrutura. `convert_row()` valida: aplica as regras deste programa.
