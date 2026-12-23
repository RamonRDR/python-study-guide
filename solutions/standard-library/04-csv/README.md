# Controlling CSV Dialects and Tabular Text Contracts: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../standard-library/04-csv/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [results_contract.py](results_contract.py).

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

### Output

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

## Why it works

- `DictReader` hides problems of shape: it puts extra values in the key `None` and fills missing ones with `None`. The two tests make them visible.
- The header is checked before the rows. With a duplicate name, the dictionary would keep only the last column.
- The message counts records and not lines, because one record with a line break uses two lines.
- `csv` quotes the comma and the line break by itself, so the text can be decoded and encoded without a change.
- `extrasaction="raise"` is the default. Writing it shows that the rejection is intentional.
