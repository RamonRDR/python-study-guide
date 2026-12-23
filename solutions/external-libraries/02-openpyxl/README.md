# Automating Excel Workbooks with `openpyxl`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../external-libraries/02-openpyxl/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [monthly_operations.py](monthly_operations.py).

```python
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from zipfile import BadZipFile

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, NamedStyle, PatternFill
from openpyxl.utils.exceptions import InvalidFileException
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

HEADERS = ["Date", "Description", "Status", "Amount"]
STATUSES = ["paid", "pending"]
MONEY = "#,##0.00"
TABLE_NAME = "TransactionsTable"
HEADER_STYLE = "operations_header"


class WorkbookError(Exception):
    """Report a workbook that does not follow the contract."""


def build_workbook(rows: list[tuple[date, str, str, Decimal]], path: Path) -> None:
    if path.exists():
        raise WorkbookError(f"{path.name} already exists")
    workbook = Workbook()
    summary = workbook.active
    summary.title = "Summary"
    sheet = workbook.create_sheet("Transactions")

    header = NamedStyle(name=HEADER_STYLE)
    header.font = Font(bold=True, color="FFFFFF")
    header.fill = PatternFill("solid", fgColor="1F4E78")
    workbook.add_named_style(header)

    sheet.append(HEADERS)
    for row in rows:
        sheet.append(row)
    last_row = len(rows) + 1
    for cell in sheet[1]:
        cell.style = HEADER_STYLE
    for row_number in range(2, last_row + 1):
        sheet.cell(row_number, 1).number_format = "yyyy-mm-dd"
        sheet.cell(row_number, 4).number_format = MONEY
    sheet.freeze_panes = "A2"

    table = Table(displayName=TABLE_NAME, ref=f"A1:D{last_row}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    sheet.add_table(table)

    choices = DataValidation(type="list", formula1=f'"{",".join(STATUSES)}"', allow_blank=False)
    choices.add(f"C2:C{last_row}")
    sheet.add_data_validation(choices)

    summary["A1"], summary["B1"] = "Metric", "Value"
    for cell in summary[1]:
        cell.style = HEADER_STYLE
    summary["A2"] = "Total"
    summary["B2"] = f"=SUM(Transactions!D2:D{last_row})"
    summary["B2"].number_format = MONEY
    workbook.save(path)


def open_workbook(path: Path, read_only: bool = False) -> Workbook:
    try:
        return load_workbook(path, read_only=read_only)
    except (OSError, InvalidFileException, BadZipFile, KeyError) as error:
        raise WorkbookError(f"cannot open {path.name}") from error


def verify_workbook(path: Path, row_count: int) -> None:
    workbook = open_workbook(path)
    if workbook.sheetnames != ["Summary", "Transactions"]:
        raise WorkbookError(f"{path.name}: unexpected sheets {workbook.sheetnames}")
    sheet = workbook["Transactions"]
    checks = {
        "formula": workbook["Summary"]["B2"].value == f"=SUM(Transactions!D2:D{row_count + 1})",
        "table": list(sheet.tables) == [TABLE_NAME],
        "validation": len(sheet.data_validations.dataValidation) == 1,
        "header style": sheet["A1"].style == HEADER_STYLE and sheet["A1"].font.bold,
        "frozen header": sheet.freeze_panes == "A2",
        "money format": sheet["D2"].number_format == MONEY,
    }
    for name, passed in checks.items():
        print(f"{name}: {'ok' if passed else 'FAILED'}")
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise WorkbookError(f"{path.name}: failed checks {failed}")


def total_from_file(path: Path) -> Decimal:
    workbook = open_workbook(path, read_only=True)
    try:
        rows = workbook["Transactions"].iter_rows(min_row=2, min_col=4, max_col=4, values_only=True)
        return sum((Decimal(str(amount)) for (amount,) in rows), Decimal("0"))
    finally:
        workbook.close()


def main() -> None:
    rows = [
        (
            date(2026, 3, 1) + timedelta(days=number),
            f"Fictional purchase {number + 1}",
            STATUSES[number % 2],
            Decimal("10.25") * (number + 1),
        )
        for number in range(10)
    ]
    path = Path("monthly_operations.xlsx")
    build_workbook(rows, path)
    verify_workbook(path, len(rows))
    print("Total computed by Python:", total_from_file(path))
    print("Same as the source:", total_from_file(path) == sum(row[3] for row in rows))

    try:
        open_workbook(Path("missing.xlsx"))
    except WorkbookError as error:
        print("Expected failure:", error)


if __name__ == "__main__":
    main()
```

### Output

```text
formula: ok
table: ok
validation: ok
header style: ok
frozen header: ok
money format: ok
Total computed by Python: 563.75
Same as the source: True
Expected failure: cannot open missing.xlsx
```

## Extension challenges

- **Chart:** create a `BarChart`, give it a `Reference` to numeric cells and call `summary.add_chart(chart, "D2")`. If the cells hold formulas, the chart needs a program that calculates them.
- **Defined name:** `workbook.defined_names["total"] = DefinedName("total", attr_text="Summary!$B$2")`. After the reload, check `workbook.defined_names["total"].attr_text`.
- **Write-only mode:** `Workbook(write_only=True)` uses little memory for many rows, but you can only append rows in order and save once. Choose the normal mode to go back and edit cells, as this solution does.
- **pandas:** clean and group in pandas, then send `frame.itertuples(index=False, name=None)` to `build_workbook()`. The workbook code receives ready rows.
- **`.xlsm`:** copy the file, load the copy with `keep_vba=True`, change one cell, save it with the extension `.xlsm`, and compare the bytes of `xl/vbaProject.bin` in the two ZIP files. Then open it in Excel, because the comparison does not prove that the macros run.

## Why it works

- openpyxl writes the formula as text and does not calculate it. Until Excel or LibreOffice opens and saves the file, there is no calculated value: `data_only=True` would return `None`. So the test verifies the formula, and Python calculates its own total from the rows.
- One `NamedStyle` serves every header cell. To change the look, change one place.
- The number format changes only what Excel shows. The cell still stores a number, which returns as `float` or `int`; `Decimal(str(amount))` avoids the binary tail in the sum.
- The validation list helps the person who types in Excel. It does not check the values that Python writes.
- A read-only workbook keeps the file open, so `finally` closes it.
