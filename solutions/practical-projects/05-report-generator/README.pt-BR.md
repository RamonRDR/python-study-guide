# Projeto 05 · Gerador de Relatórios: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../practical-projects/05-report-generator/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

O código abaixo usa o módulo do projeto sem mudá-lo, então execute-o a partir de uma cópia deste repositório. No seu projeto, você pode acrescentar as mesmas funções ao módulo e escrever as conferências como testes.

## Solução

Arquivo: [report_extensions.py](report_extensions.py).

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

### Saída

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

## As decisões

- **JSON:** datas, status e decimais viram texto no renderizador, e o modelo mantém os tipos. A ordem das chaves é a ordem do código, então o mesmo relatório sempre dá o mesmo texto.
- **No projeto:** acrescente `JSON = "json"` a `ReportFormat`, o sufixo `.json` a `_FORMAT_SUFFIX` e um caminho em `render_report()`. O Python não permite que outro módulo estenda um enum com membros, então esta página usa uma função separada.
- **Equipes:** `TeamSummary` é mais claro que uma tupla de cinco valores, porque `team.average_minutes` diz o que é. `Support` e `support` são a mesma equipe, como no projeto.
- **Detalhes:** esconder os registros muda a apresentação e não o cálculo. Por isso a opção pertence ao renderizador, e o relatório sempre tem os dados completos. No projeto, prefira uma opção que não escreva a seção a cortar o texto pronto.
