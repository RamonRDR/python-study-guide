# Project 01 · Expense Tracker: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../practical-projects/01-expense-tracker/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

The code below uses the module of the project without changing it, so run it from a copy of this repository. In your own project, you can add the same functions to the module and write the checks as tests.

## Solution

File: [tracker_extensions.py](tracker_extensions.py).

```python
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
    month_expenses = ExpenseTracker(in_month(tracker.expenses, year, month))
    result = []
    for category, value in budgets.items():
        budget = parse_amount(value)
        spent = month_expenses.total(category)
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
```

### Output · tracker_extensions.py

```text
One date: ['Bus pass']
Range: ['Notebook', 'Bus pass']
February: ['Bus pass', 'Python book']
Rejected: the start date cannot be after the end date
Updated: 25.00
Not found: expense 4 does not exist
Rejected: amount must be greater than zero | still 25.00
Same after a reload: True
Next identifier: 5
Spent in January: 20.00 0.00
Study: budget 100.00, spent 60.00, remaining 40.00, used 60.0%
Transport: budget 40.00, spent 45.00, remaining -5.00, used 112.5%
```

File: [expense_reports.py](expense_reports.py).

```python
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "01-expense-tracker"
sys.path.insert(0, str(PROJECT))

from decimal import Decimal
import tempfile

from expense_tracker import ExpenseTracker
from openpyxl import Workbook, load_workbook
from openpyxl.worksheet.table import Table
import pandas as pd


def summarize_csv(path: Path) -> pd.DataFrame:
    """Return one row for each month and category, with Decimal totals."""
    # Without keep_default_na=False, a category named "N/A" would become a missing
    # value, and groupby() would drop its expenses without a warning.
    frame = pd.read_csv(path, dtype="str", keep_default_na=False)
    frame["amount"] = frame["amount"].map(Decimal)
    frame["month"] = frame["spent_on"].str[:7]
    return frame.groupby(["month", "category"], as_index=False)["amount"].sum()


def append_rows(sheet, headers: list[str], rows: list[tuple], amount_column: int) -> None:
    sheet.append(headers)
    for row in rows:
        sheet.append(row)
        for cell in sheet[sheet.max_row]:
            if cell.data_type == "f":
                cell.data_type = "s"  # A text that starts with "=" is not a formula here.
        sheet.cell(sheet.max_row, amount_column).number_format = "#,##0.00"


def write_workbook(tracker: ExpenseTracker, summary: pd.DataFrame, path: Path) -> None:
    workbook = Workbook()
    raw = workbook.active
    raw.title = "Expenses"
    append_rows(
        raw,
        ["Date", "Description", "Category", "Amount"],
        [(item.spent_on, item.description, item.category, item.amount) for item in tracker.expenses],
        amount_column=4,
    )
    raw.add_table(Table(displayName="ExpensesTable", ref=f"A1:D{raw.max_row}"))

    categories = workbook.create_sheet("By category")
    totals = sorted(tracker.totals_by_category().items())
    append_rows(categories, ["Category", "Total"], totals, amount_column=2)

    months = workbook.create_sheet("By month")
    by_month = summary.groupby("month")["amount"].sum()
    append_rows(months, ["Month", "Total"], list(by_month.items()), amount_column=2)
    workbook.save(path)


tracker = ExpenseTracker()
tracker.add("2026-01-31", "Notebook", "Study", "20.10")
tracker.add("2026-02-01", "Bus pass", "Transport", "45.00")
tracker.add("2026-02-28", "Python book", "Study", "60.20")
tracker.add("2026-02-28", "=2+2 workshop", "N/A", "12.00")

with tempfile.TemporaryDirectory() as folder:
    summary = summarize_csv(tracker.export_csv(Path(folder) / "expenses.csv"))
    print(summary.to_string(index=False))
    print("Same total as the tracker:", summary["amount"].sum() == tracker.total())

    path = Path(folder) / "expenses.xlsx"
    write_workbook(tracker, summary, path)
    workbook = load_workbook(path)
    for sheet in workbook:
        print(sheet.title, list(sheet.iter_rows(min_row=2, values_only=True))[-1][-1])
    print("Description:", workbook["Expenses"]["B5"].value, workbook["Expenses"]["B5"].data_type)
    print("Table:", list(workbook["Expenses"].tables))
    print("Format:", workbook["By month"]["B2"].number_format)
```

### Output · expense_reports.py

```text
  month  category amount
2026-01     Study  20.10
2026-02       N/A  12.00
2026-02     Study  60.20
2026-02 Transport  45.00
Same total as the tracker: True
Expenses 12
By category 45
By month 117.2
Description: =2+2 workshop s
Table: ['ExpensesTable']
Format: #,##0.00
```

## The decisions

- **Dates:** the two limits belong to the period. One date and one month use the same function, so the rule exists in one place.
- **Editing:** an unknown identifier is an error, and an invalid change leaves the old expense. The file keeps the identifiers and `next_id`: without it, a deleted number could return with another expense after a reload.
- **Budgets:** the budget is monthly, so only the expenses of that month count. The remaining amount can be negative and the percentage can pass 100. Hiding this would hide exactly what the person needs to know. The subtraction, the percentage and the pandas total use the 28 digits of the default `Decimal` context, enough for personal expenses.
- **pandas:** the amount enters as text and becomes `Decimal`. `keep_default_na=False` keeps a category named `N/A` as text; without it, pandas would drop that expense from the totals. The final comparison proves that the report and the tracker agree.
- **Excel:** the workbook is a view of the data. The program opens it again and reads the last value of each sheet, which Excel stores as a binary number. openpyxl would write a description that starts with `=` as a formula, so the code marks it as text.
