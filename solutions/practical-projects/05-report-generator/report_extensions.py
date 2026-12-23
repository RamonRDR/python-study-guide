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
