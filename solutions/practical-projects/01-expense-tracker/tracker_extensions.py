from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "01-expense-tracker"
sys.path.insert(0, str(PROJECT))

from calendar import monthrange
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, replace
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
import json

from expense_tracker import Expense, ExpenseTracker, parse_amount, parse_date


class ExpenseNotFoundError(LookupError):
    """Report an identifier that the tracker does not have."""


def between(expenses: Iterable[Expense], start: date | str, end: date | str) -> tuple[Expense, ...]:
    """Return the expenses of a period. Both limits belong to it."""
    first, last = parse_date(start), parse_date(end)
    if first > last:
        raise ValueError("the start date cannot be after the end date")
    return tuple(expense for expense in expenses if first <= expense.spent_on <= last)


def on_date(expenses: Iterable[Expense], day: date | str) -> tuple[Expense, ...]:
    return between(expenses, day, day)


def in_month(expenses: Iterable[Expense], year: int, month: int) -> tuple[Expense, ...]:
    last_day = monthrange(year, month)[1]
    return between(expenses, date(year, month, 1), date(year, month, last_day))


class EditableTracker:
    """Give each expense an identifier that is never used again."""

    def __init__(self) -> None:
        self._expenses: dict[int, Expense] = {}
        self._next_id = 1

    @property
    def expenses(self) -> dict[int, Expense]:
        return self._expenses.copy()

    def add(self, expense: Expense) -> int:
        expense_id = self._next_id
        self._expenses[expense_id] = expense
        self._next_id += 1
        return expense_id

    def _require(self, expense_id: int) -> Expense:
        if expense_id not in self._expenses:
            raise ExpenseNotFoundError(f"expense {expense_id} does not exist")
        return self._expenses[expense_id]

    def update(self, expense_id: int, **changes: object) -> Expense:
        # replace() creates another Expense, so every rule is checked again.
        updated = replace(self._require(expense_id), **changes)
        self._expenses[expense_id] = updated
        return updated

    def delete(self, expense_id: int) -> Expense:
        removed = self._require(expense_id)
        del self._expenses[expense_id]
        return removed

    def to_json(self) -> str:
        records = {key: expense.to_record() for key, expense in self._expenses.items()}
        return json.dumps({"next_id": self._next_id, "expenses": records}, ensure_ascii=False)

    @classmethod
    def from_json(cls, text: str) -> "EditableTracker":
        data = json.loads(text)
        tracker = cls()
        for key, record in data["expenses"].items():
            tracker._expenses[int(key)] = Expense.from_record(record)
        tracker._next_id = data["next_id"]
        if tracker._next_id <= max(tracker._expenses, default=0):
            raise ValueError("next_id would repeat an existing identifier")
        return tracker


@dataclass(frozen=True)
class BudgetStatus:
    category: str
    budget: Decimal
    spent: Decimal
    remaining: Decimal
    percentage_used: Decimal


def compare_with_budgets(
    tracker: ExpenseTracker, year: int, month: int, budgets: Mapping[str, Decimal | str]
) -> list[BudgetStatus]:
    """Compare each monthly budget with the expenses of that month only."""
    result = []
    for category, value in budgets.items():
        budget = parse_amount(value)
        expenses = in_month(tracker.filter_by_category(category), year, month)
        spent = sum((expense.amount for expense in expenses), Decimal("0.00"))
        percentage = (spent / budget * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        result.append(BudgetStatus(category, budget, spent, budget - spent, percentage))
    return result


tracker = ExpenseTracker()
tracker.add("2026-01-31", "Notebook", "Study", "20.00")
tracker.add("2026-02-01", "Bus pass", "Transport", "45.00")
tracker.add("2026-02-28", "Python book", "Study", "60.00")
tracker.add("2026-03-01", "Coffee", "Food", "8.50")


def names(expenses: Iterable[Expense]) -> list[str]:
    return [expense.description for expense in expenses]


print("One date:", names(on_date(tracker.expenses, "2026-02-01")))
print("Range:", names(between(tracker.expenses, "2026-01-31", "2026-02-01")))
print("February:", names(in_month(tracker.expenses, 2026, 2)))
try:
    between(tracker.expenses, "2026-03-01", "2026-02-01")
except ValueError as error:
    print("Rejected:", error)

editable = EditableTracker()
ids = [editable.add(expense) for expense in tracker.expenses]
print("Updated:", editable.update(ids[0], amount="25.00").amount)
editable.delete(ids[3])
try:
    editable.delete(ids[3])
except ExpenseNotFoundError as error:
    print("Not found:", error)
try:
    editable.update(ids[0], amount="-1")
except ValueError as error:
    print("Rejected:", error, "| still", editable.expenses[ids[0]].amount)
restored = EditableTracker.from_json(editable.to_json())
print("Same after a reload:", restored.expenses == editable.expenses)
print("Next identifier:", restored.add(tracker.expenses[0]))

budgets = {"Study": "100.00", "Transport": "40.00"}
january = [status.spent for status in compare_with_budgets(tracker, 2026, 1, budgets)]
print("Spent in January:", *january)
for status in compare_with_budgets(tracker, 2026, 2, budgets):
    print(
        f"{status.category}: budget {status.budget}, spent {status.spent}, "
        f"remaining {status.remaining}, used {status.percentage_used}%"
    )
