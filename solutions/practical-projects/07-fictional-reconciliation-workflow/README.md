# Fictional Reconciliation Workflow: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../practical-projects/07-fictional-reconciliation-workflow/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

The code below uses the module of the project without changing it, so run it from a copy of this repository. In your own project, you can add the same functions to the module and write the checks as tests.

## Solution

File: [reconciliation_extensions.py](reconciliation_extensions.py).

```python
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "07-fictional-reconciliation-workflow"
sys.path.insert(0, str(PROJECT))

from collections.abc import Iterable
import csv
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import io

from reconciliation import (
    ReconciliationItem,
    ReconciliationRecord,
    ReconciliationReport,
    ReconciliationStatus,
    reconcile,
)


def read_records(text: str) -> list[ReconciliationRecord]:
    """Read reference_id, period and amount. The reference and period form the key."""
    reader = csv.DictReader(io.StringIO(text, newline=""), strict=True)
    if reader.fieldnames != ["reference_id", "period", "amount"]:
        raise ValueError("the header must be reference_id,period,amount")
    records = []
    for number, row in enumerate(reader, start=1):
        if None in row or None in row.values():
            raise ValueError(f"record {number}: wrong number of fields")
        reference, period = row["reference_id"].strip(), row["period"].strip()
        if not reference or not period or "|" in reference + period:
            raise ValueError(f"record {number}: invalid key")
        try:
            amount = Decimal(row["amount"].strip())
        except InvalidOperation as error:
            raise ValueError(f"record {number}: invalid amount") from error
        records.append(ReconciliationRecord(f"{reference}|{period}", amount))
    return records


@dataclass(frozen=True)
class ReviewPolicy:
    """Decide which items need a person. The report itself stays exact."""

    tolerance: Decimal = Decimal("0.00")
    ignore_right_only: bool = False

    def __post_init__(self) -> None:
        if not self.tolerance.is_finite() or self.tolerance < 0:
            raise ValueError("tolerance must be zero or more")

    def needs_review(self, item: ReconciliationItem) -> bool:
        if item.status is ReconciliationStatus.MATCHED:
            return False
        if item.status is ReconciliationStatus.AMOUNT_MISMATCH:
            # abs() would round to the 28 digits of the default context.
            return item.difference.copy_abs() > self.tolerance
        return not (item.status is ReconciliationStatus.RIGHT_ONLY and self.ignore_right_only)


def unresolved(report: ReconciliationReport, policy: ReviewPolicy) -> tuple[ReconciliationItem, ...]:
    return tuple(item for item in report.items if policy.needs_review(item))


def render_markdown(report: ReconciliationReport, items: Iterable[ReconciliationItem]) -> str:
    def cell(text: object) -> str:
        return str(text).replace("\\", "\\\\").replace("|", "\\|")

    lines = [
        f"| Key | Status | {cell(report.left_name)} | {cell(report.right_name)} | Difference |",
        "| --- | --- | ---: | ---: | ---: |",
    ]
    for item in items:
        left = item.left.amount if item.left else "-"
        right = item.right.amount if item.right else "-"
        difference = item.difference if item.difference is not None else "-"
        values = (item.reference_id, item.status.value, left, right, difference)
        lines.append("| " + " | ".join(cell(value) for value in values) + " |")
    return "\n".join(lines) + "\n"


def record(reference: str, amount: str) -> ReconciliationRecord:
    return ReconciliationRecord(reference, Decimal(amount))


shared = [("REF-001", "150.00", "150.00"), ("REF-002", "275.50", "270.50")]
added = [("REF-005", "80.00", "95.50")]
north = [record(key, left) for key, left, _ in shared + added] + [record("REF-003", "100.00")]
south = [record(key, right) for key, _, right in shared + added] + [record("REF-004", "100.00")]
report = reconcile(north, south, left_name="North", right_name="South")
item = next(item for item in report.items if item.reference_id == "REF-005")
print("REF-005:", item.status, item.difference)
print("Mismatches:", report.summary.amount_mismatches)
print("Total absolute difference:", report.summary.total_absolute_difference)

bank = "reference_id,period,amount\nA-1,2026-01,10.00\nA-1,2026-02,20.00\nB-2,2026-01,5.00\n"
ledger = "reference_id,period,amount\nA-1,2026-01,10.05\nA-1,2026-02,20.06\nC-3,2026-01,1.00\n"
report = reconcile(read_records(bank), read_records(ledger), left_name="Bank", right_name="Ledger")
policy = ReviewPolicy(tolerance=Decimal("0.05"), ignore_right_only=True)
print("All items:", len(report.items))
large = reconcile([record("BIG", "1" + "0" * 30 + ".01")], [record("BIG", "0.00")])
print("Large difference:", len(unresolved(large, ReviewPolicy(Decimal("1" + "0" * 30)))))
print("To review:", [item.reference_id for item in unresolved(report, policy)])
print(render_markdown(report, unresolved(report, policy)), end="")

try:
    read_records("reference_id,period,amount\nA-1,2026-01,ten\n")
except ValueError as error:
    print("Rejected:", error)
```

### Output

```text
REF-005: amount_mismatch -15.50
Mismatches: 2
Total absolute difference: 20.50
All items: 4
Large difference: 1
To review: ['A-1|2026-02', 'B-2|2026-01']
| Key | Status | Bank | Ledger | Difference |
| --- | --- | ---: | ---: | ---: |
| A-1\|2026-02 | amount_mismatch | 20.00 | 20.06 | -0.06 |
| B-2\|2026-01 | left_only | 5.00 | - | - |
Rejected: record 1: invalid amount
```

## Exercise: the predictions

- This solution chose 80.00 in the first source and 95.50 in the second.
- **Status:** `amount_mismatch`, because the reference exists in both and the amounts differ.
- **Signed difference:** 80.00 - 95.50 = -15.50. It is always left minus right.
- **Mismatches:** 2, together with `REF-002`.
- **Total absolute difference:** 5.00 + 15.50 = 20.50. The signs do not cancel, and the records that exist on only one side do not enter.

## Extension challenges

- **1. Tolerance:** a difference of 0.05 is accepted and 0.06 is not. The two lines of `A-1` test exactly this limit. The project accepts amounts of 100 digits, so the comparison uses `copy_abs()`, which never rounds.
- **2. CSV:** the reading finishes before the reconciliation. One invalid line stops everything, because an incomplete comparison would look correct.
- **3. Composite key:** the reference and the period form one text with `|`, which is forbidden inside each part, so two different pairs never give the same key. A larger project would use a small `dataclass` as the key.
- **4. Markdown:** the function receives a finished report, and `reconcile()` did not change. The bar is escaped, because it separates columns.
- **5. Unresolved items:** they are a selection. The complete report still has the four items.
- **6. Policy:** one object with names and its own check replaces loose Boolean parameters. The exact status does not change, so it is always possible to see what the tolerance accepted.
