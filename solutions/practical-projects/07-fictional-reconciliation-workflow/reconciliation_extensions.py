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
