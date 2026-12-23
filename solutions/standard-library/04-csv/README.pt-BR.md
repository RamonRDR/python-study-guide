# Controlando Dialetos CSV e Contratos de Texto Tabular: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../standard-library/04-csv/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [results_contract.py](results_contract.py).

```python
import csv
from io import StringIO

FIELDS = ["name", "score", "status"]
STATUSES = {"complete", "review"}


def decode_results(text: str) -> list[dict[str, str | int]]:
    reader = csv.DictReader(StringIO(text, newline=""), strict=True)
    header = reader.fieldnames or []
    if len(set(header)) != len(header):
        raise ValueError("duplicate header name")
    if header != FIELDS:
        raise ValueError(f"the header must be {','.join(FIELDS)}")

    records: list[dict[str, str | int]] = []
    for number, row in enumerate(reader, start=1):
        if None in row:
            raise ValueError(f"record {number}: extra field")
        if None in row.values():
            raise ValueError(f"record {number}: missing field")

        # Policy: outer spaces of the name are not significant.
        name = row["name"].strip()
        if not name:
            raise ValueError(f"record {number}: empty name")
        try:
            score = int(row["score"])
        except ValueError as error:
            raise ValueError(f"record {number}: score is not an integer") from error
        if not 0 <= score <= 100:
            raise ValueError(f"record {number}: score is outside 0 to 100")
        if row["status"] not in STATUSES:
            raise ValueError(f"record {number}: unknown status")
        records.append({"name": name, "score": score, "status": row["status"]})
    return records


def encode_results(records: list[dict[str, str | int]]) -> str:
    output = StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, extrasaction="raise", lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return output.getvalue()


cases = {
    "valid rows": "name,score,status\nMina,90,complete\nNoah,45,review\n",
    "wrong header order": "score,name,status\n90,Mina,complete\n",
    "duplicate header": "name,name,status\nMina,Mina,complete\n",
    "extra field": "name,score,status\nMina,90,complete,extra\n",
    "missing field": "name,score,status\nMina,90\n",
    "score = text": "name,score,status\nMina,high,complete\n",
    "score = 101": "name,score,status\nMina,101,complete\n",
    "unknown status": "name,score,status\nMina,90,done\n",
    "comma": 'name,score,status\n"Lee, Mina",90,complete\n',
    "embedded newline": 'name,score,status\n"Mina\nLee",90,complete\n',
}

for name, text in cases.items():
    try:
        records = decode_results(text)
    except ValueError as error:
        print(f"{name}: rejected, {error}")
    else:
        print(f"{name}: accepted, same text again: {encode_results(records) == text}")

try:
    encode_results([{"name": "Mina", "score": 90, "status": "review", "note": "?"}])
except ValueError as error:
    print("unexpected key: rejected,", error)
```

### Saída

```text
valid rows: accepted, same text again: True
wrong header order: rejected, the header must be name,score,status
duplicate header: rejected, duplicate header name
extra field: rejected, record 1: extra field
missing field: rejected, record 1: missing field
score = text: rejected, record 1: score is not an integer
score = 101: rejected, record 1: score is outside 0 to 100
unknown status: rejected, record 1: unknown status
comma: accepted, same text again: True
embedded newline: accepted, same text again: True
unexpected key: rejected, dict contains fields not in fieldnames: 'note'
```

## Por que funciona

- `DictReader` esconde problemas de formato: põe valores a mais na chave `None` e preenche os ausentes com `None`. Os dois testes os tornam visíveis.
- O cabeçalho é conferido antes das linhas. Com um nome duplicado, o dicionário manteria só a última coluna.
- A mensagem conta registros e não linhas, porque um registro com quebra de linha ocupa duas linhas.
- O `csv` põe entre aspas a vírgula e a quebra de linha sozinho, então o texto pode ser lido e gravado de novo sem mudança.
- `extrasaction="raise"` é o padrão. Escrevê-lo mostra que a rejeição é intencional.
