# Working with TXT, CSV, and JSON: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../errors-files-and-modules/04-txt-csv-and-json/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_export.py](study_export.py).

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

### Output

```text
Same data: True
files
programação, parte 1
```

## Why it works

- The program writes `True` in the CSV as text. The mapping accepts only the two known texts, and any other one stops the program with a clear error.
- JSON keeps numbers and booleans, so `json.load()` needs no conversion. The comparison shows that nothing was lost.

## Answers

1. The `csv` module writes its own line endings. Without `newline=""`, Windows would add another character and blank lines could appear.
2. CSV has no types: every value read is text. `"92" >= 80` would raise `TypeError`.
3. Any non-empty text is true, so `bool("False")` is `True`.
4. `json.JSONDecodeError`, which is a type of `ValueError`.
5. It would cut the note at every comma, also inside quotation marks. The second topic of the example shows the problem.
6. `DictReader` and `json.load()` parse: they turn text into a structure. `convert_row()` validates: it applies the rules of this program.
