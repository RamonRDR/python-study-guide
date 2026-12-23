# Project 05 · Report Generator: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../practical-projects/05-report-generator/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

The code below uses the module of the project without changing it, so run it from a copy of this repository. In your own project, you can add the same functions to the module and write the checks as tests.

## Solution

File: [report_extensions.py](report_extensions.py).

```python
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "05-report-generator"
sys.path.insert(0, str(PROJECT))

from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
import json

from report_generator import (
    ActivityRecord,
    OperationalReport,
    WorkStatus,
    build_report,
    render_text_report,
)

CENT = Decimal("0.01")


@dataclass(frozen=True)
class TeamSummary:
    team: str
    record_count: int
    total_minutes: int
    average_minutes: Decimal
    completion_percentage: Decimal


def summarize_teams(report: OperationalReport) -> tuple[TeamSummary, ...]:
    groups: dict[str, list[ActivityRecord]] = {}
    for record in report.records:
        groups.setdefault(record.team.casefold(), []).append(record)

    summaries = []
    for _, records in sorted(groups.items()):
        count = len(records)
        total = sum(record.duration_minutes for record in records)
        completed = sum(record.status is WorkStatus.COMPLETED for record in records)
        summaries.append(
            TeamSummary(
                team=records[0].team,
                record_count=count,
                total_minutes=total,
                average_minutes=(Decimal(total) / count).quantize(CENT, rounding=ROUND_HALF_UP),
                completion_percentage=(Decimal(completed * 100) / count).quantize(
                    CENT, rounding=ROUND_HALF_UP
                ),
            )
        )
    return tuple(summaries)


def render_json_report(report: OperationalReport, include_records: bool = True) -> str:
    """Convert dates, enums and decimals to text only here, at the output."""
    summary = report.summary
    data: dict[str, object] = {
        "title": report.window.title,
        "period": {
            "start": report.window.start_date.isoformat(),
            "end": report.window.end_date.isoformat(),
        },
        "source_records": report.source_record_count,
        "included_records": report.included_record_count,
        "total_minutes": summary.total_duration_minutes,
        "completion_percentage": str(summary.completion_percentage),
        "teams": [
            {
                "team": team.team,
                "records": team.record_count,
                "total_minutes": team.total_minutes,
                "average_minutes": str(team.average_minutes),
                "completion_percentage": str(team.completion_percentage),
            }
            for team in summarize_teams(report)
        ],
    }
    if include_records:
        data["records"] = [
            {
                "id": record.activity_id,
                "team": record.team,
                "status": record.status.value,
                "minutes": record.duration_minutes,
                "date": record.occurred_on.isoformat(),
            }
            for record in report.records
        ]
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def render_text_summary(report: OperationalReport) -> str:
    """Return the text report without its last section."""
    summary, _, _ = render_text_report(report).rpartition("\n\nRECORDS\n")
    return summary + "\n"


report = build_report(
    [
        ActivityRecord(1, "Support", WorkStatus.COMPLETED, 30, date(2026, 8, 1)),
        ActivityRecord(2, "support", WorkStatus.BLOCKED, 15, date(2026, 8, 2)),
        ActivityRecord(3, "Finance", WorkStatus.COMPLETED, 20, date(2026, 8, 3)),
    ],
    title="August",
    start_date=date(2026, 8, 1),
    end_date=date(2026, 8, 31),
)

short = render_json_report(report, include_records=False)
print(short, end="")
complete = json.loads(render_json_report(report))
print("Records in the complete JSON:", len(complete["records"]), complete["records"][0])
print("Same text twice:", short == render_json_report(report, include_records=False))
print("RECORDS in the text summary:", "RECORDS" in render_text_summary(report))
```

### Output

```text
{
  "title": "August",
  "period": {
    "start": "2026-08-01",
    "end": "2026-08-31"
  },
  "source_records": 3,
  "included_records": 3,
  "total_minutes": 65,
  "completion_percentage": "66.67",
  "teams": [
    {
      "team": "Finance",
      "records": 1,
      "total_minutes": 20,
      "average_minutes": "20.00",
      "completion_percentage": "100.00"
    },
    {
      "team": "Support",
      "records": 2,
      "total_minutes": 45,
      "average_minutes": "22.50",
      "completion_percentage": "50.00"
    }
  ]
}
Records in the complete JSON: 3 {'id': 1, 'team': 'Support', 'status': 'completed', 'minutes': 30, 'date': '2026-08-01'}
Same text twice: True
RECORDS in the text summary: False
```

## The decisions

- **JSON:** dates, status and decimals become text in the renderer, and the model keeps its types. The order of the keys is the order of the code, so the same report always gives the same text.
- **In the project:** add `JSON = "json"` to `ReportFormat`, its suffix `.json` to `_FORMAT_SUFFIX` and one branch to `render_report()`. Python does not allow another module to extend an enum with members, so this page uses a separate function.
- **Teams:** `TeamSummary` is clearer than a tuple of five values, because `team.average_minutes` says what it is. `Support` and `support` are the same team, as in the project.
- **Details:** hiding the records changes the presentation and not the calculation. For this reason the option belongs to the renderer, and the report always has the complete data. In the project, prefer an option that does not write the section to cutting the finished text.
