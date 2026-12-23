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
