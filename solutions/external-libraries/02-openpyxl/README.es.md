# Automatizando Libros de Excel con `openpyxl`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../external-libraries/02-openpyxl/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [monthly_operations.py](monthly_operations.py).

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

### Salida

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

## Retos de extensión

- **Gráfico:** crea un `BarChart`, dale un `Reference` a celdas numéricas y llama a `summary.add_chart(chart, "D2")`. Si las celdas tienen fórmulas, el gráfico necesita un programa que las calcule.
- **Nombre definido:** `workbook.defined_names["total"] = DefinedName("total", attr_text="Summary!$B$2")`. Después de reabrir, comprueba `workbook.defined_names["total"].attr_text`.
- **Modo de solo escritura:** `Workbook(write_only=True)` usa poca memoria con muchas filas, pero solo puedes añadir filas en orden y guardar una vez. Elige el modo normal para volver y editar celdas, como en esta solución.
- **pandas:** limpia y agrupa en pandas y después envía `frame.itertuples(index=False, name=None)` a `build_workbook()`. El código del libro recibe filas listas.
- **`.xlsm`:** copia el archivo, abre la copia con `keep_vba=True`, cambia una celda, guárdala con la extensión `.xlsm` y compara los bytes de `xl/vbaProject.bin` en los dos archivos ZIP. Después ábrelo en Excel, porque la comparación no demuestra que las macros funcionen.

## Por qué funciona

- openpyxl escribe la fórmula como texto y no la calcula. Hasta que Excel o LibreOffice abre y guarda el archivo, no existe un valor calculado: `data_only=True` devolvería `None`. Por eso la prueba comprueba la fórmula, y Python calcula su propio total a partir de las filas.
- Un `NamedStyle` sirve para todas las celdas de cabecera. Para cambiar el aspecto, cambia un solo lugar.
- El formato de número cambia solo lo que muestra Excel. La celda sigue guardando un número, que vuelve como `float` o `int`; `Decimal(str(amount))` evita el resto binario en la suma.
- La lista de validación ayuda a quien escribe en Excel. No comprueba los valores que escribe Python.
- Un libro de solo lectura mantiene el archivo abierto, así que `finally` lo cierra.
