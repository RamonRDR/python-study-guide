# Project 04 · CSV Analyzer: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../practical-projects/04-csv-analyzer/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

The code below uses the module of the project without changing it, so run it from a copy of this repository. In your own project, you can add the same functions to the module and write the checks as tests.

## Solution

File: [analyzer_extensions.py](analyzer_extensions.py).

```python
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "04-csv-analyzer"
sys.path.insert(0, str(PROJECT))

from collections.abc import Callable, Iterable, Mapping
import csv
from dataclasses import dataclass
from datetime import date
import io

from csv_analyzer import (
    IncidentRecord,
    RejectedRow,
    Severity,
    filter_incidents,
    parse_incident_csv_text,
    parse_iso_date,
    parse_positive_integer,
)


@dataclass(frozen=True)
class ColumnSpec:
    name: str
    parser: Callable[[str], object]
    required: bool = True
    default: object = None
    normalizer: Callable[[str], str] = str.strip
    unique: bool = False


def parse_row(
    row: Mapping[str, str], specs: Iterable[ColumnSpec], seen: dict[str, set[object]]
) -> tuple[dict[str, object], list[str]]:
    """Return the converted values and every problem of one row."""
    values: dict[str, object] = {}
    problems: list[str] = []
    reserved: dict[str, object] = {}
    for spec in specs:
        text = spec.normalizer(row.get(spec.name) or "")
        if not text:
            if spec.required:
                problems.append(f"{spec.name} is required")
            values[spec.name] = spec.default
            continue
        try:
            value = spec.parser(text)
        except ValueError as error:
            problems.append(str(error))
            continue
        if spec.unique:
            reserved[spec.name] = value
            if value in seen.setdefault(spec.name, set()):
                problems.append(f"{spec.name} {value} is duplicated")
        values[spec.name] = value
    if not problems:
        for name, value in reserved.items():
            seen[name].add(value)
    return values, problems


def protect_cell(text: str) -> str:
    """Stop a spreadsheet program from reading the text as a formula."""
    return "'" + text if text.startswith(("=", "+", "-", "@", "\t", "\r")) else text


def export_rejections(rows: Iterable[RejectedRow]) -> str:
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["row_number", "field", "message"])
    for row in rows:
        for issue in row.issues:
            writer.writerow([row.row_number, protect_cell(issue.field), protect_cell(issue.message)])
    return output.getvalue()


def filter_by_date(
    records: Iterable[IncidentRecord], start: date | None = None, end: date | None = None
) -> tuple[IncidentRecord, ...]:
    """Keep the records of a period. Both limits are included and optional."""
    if start is not None and end is not None and start > end:
        raise ValueError("start cannot be after end")
    return tuple(
        record
        for record in records
        if (start is None or record.occurred_on >= start)
        and (end is None or record.occurred_on <= end)
    )


specs = [
    ColumnSpec("ticket", lambda text: parse_positive_integer(text, "ticket"), unique=True),
    ColumnSpec("opened", lambda text: parse_iso_date(text, "opened")),
    ColumnSpec("team", str, required=False, default="unassigned", normalizer=str.strip),
]
seen: dict[str, set[object]] = {}
for row in (
    {"ticket": "7", "opened": "2026-01-05", "team": " Support "},
    {"ticket": "8", "opened": "2026-01-06", "team": ""},
    {"ticket": "7", "opened": "yesterday", "team": "Support"},
    {"ticket": "", "opened": "2026-01-07"},
):
    values, problems = parse_row(row, specs, seen)
    print(problems if problems else values)

result = parse_incident_csv_text(
    "event_id,service,severity,duration_minutes,resolved,occurred_on\n"
    "1,Search,low,10,true,2026-01-01\n"
    "2,Search,high,30,false,2026-01-15\n"
    "3,Payments,high,45,true,2026-01-31\n"
    "0,Search,urgent,5,true,2026-01-31\n"
)
print(export_rejections(result.rejected_rows).strip())
print("Protected:", protect_cell("=SUM(A1:A9)"), protect_cell("normal text"))


def ids(records: Iterable[IncidentRecord]) -> list[int]:
    return [record.event_id for record in records]


print("From the 15th:", ids(filter_by_date(result.records, start=date(2026, 1, 15))))
print("Until the 15th:", ids(filter_by_date(result.records, end=date(2026, 1, 15))))
high = filter_incidents(result.records, severity=Severity.HIGH)
print("High, on the 31st:", ids(filter_by_date(high, date(2026, 1, 31), date(2026, 1, 31))))
try:
    filter_by_date(result.records, date(2026, 2, 1), date(2026, 1, 1))
except ValueError as error:
    print("Rejected:", error)
```

### Output

```text
{'ticket': 7, 'opened': datetime.date(2026, 1, 5), 'team': 'Support'}
{'ticket': 8, 'opened': datetime.date(2026, 1, 6), 'team': 'unassigned'}
['ticket 7 is duplicated', 'opened must use YYYY-MM-DD']
['ticket is required']
row_number,field,message
5,event_id,event_id must be greater than zero
5,severity,"severity must be one of: low, medium, high, critical"
Protected: '=SUM(A1:A9) normal text
From the 15th: [2, 3]
Until the 15th: [1, 2]
High, on the 31st: [3]
Rejected: start cannot be after end
```

## The decisions

- **Schema:** each column says how to clean, convert and check its value. An empty optional field receives the default, and an empty mandatory one is a problem. A rejected row does not reserve its unique value.
- **Rejections:** there is one line for each problem, so the three columns never change. The `csv` module writes the quotation marks when a message has a comma.
- **Raw values:** `RejectedRow` does not keep them, and this solution does not add them. They would help to correct the file, but they could copy private data to another place. If you need them, add one column and use the same protection.
- **Formulas:** a text that starts with `=`, `+`, `-` or `@` can be executed by a spreadsheet program. The apostrophe makes it plain text. It also changes the value, so use it only in files for people.
- **Dates:** both limits are inclusive and an inverted period is an error, not an empty result. The function works together with `filter_incidents()`.
