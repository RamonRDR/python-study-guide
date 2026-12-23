# Automatizando Workbooks do Excel com `openpyxl`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../external-libraries/02-openpyxl/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [monthly_operations.py](monthly_operations.py).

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

### Saída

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

## Desafios de extensão

- **Gráfico:** crie um `BarChart`, passe a ele um `Reference` para células numéricas e chame `summary.add_chart(chart, "D2")`. Se as células têm fórmulas, o gráfico precisa de um programa que as calcule.
- **Nome definido:** `workbook.defined_names["total"] = DefinedName("total", attr_text="Summary!$B$2")`. Depois de reabrir, confira `workbook.defined_names["total"].attr_text`.
- **Modo somente gravação:** `Workbook(write_only=True)` usa pouca memória com muitas linhas, mas você só pode acrescentar linhas em ordem e salvar uma vez. Escolha o modo normal para voltar e editar células, como nesta solução.
- **pandas:** limpe e agrupe no pandas e depois envie `frame.itertuples(index=False, name=None)` para `build_workbook()`. O código da planilha recebe linhas prontas.
- **`.xlsm`:** copie o arquivo, abra a cópia com `keep_vba=True`, mude uma célula, salve com a extensão `.xlsm` e compare os bytes de `xl/vbaProject.bin` nos dois arquivos ZIP. Depois abra no Excel, porque a comparação não prova que as macros funcionam.

## Por que funciona

- O openpyxl grava a fórmula como texto e não a calcula. Até o Excel ou o LibreOffice abrir e salvar o arquivo, não existe valor calculado: `data_only=True` devolveria `None`. Por isso o teste confere a fórmula, e o Python calcula o próprio total a partir das linhas.
- Um `NamedStyle` serve para todas as células de cabeçalho. Para mudar a aparência, mude um só lugar.
- O formato de número muda só o que o Excel mostra. A célula ainda guarda um número, que volta como `float` ou `int`; `Decimal(str(amount))` evita a sobra binária na soma.
- A lista de validação ajuda quem digita no Excel. Ela não confere os valores que o Python grava.
- Uma pasta de trabalho somente leitura mantém o arquivo aberto, então `finally` a fecha.
