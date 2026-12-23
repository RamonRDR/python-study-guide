# Flujo Ficticio de Conciliación: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../practical-projects/07-fictional-reconciliation-workflow/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

El código de abajo usa el módulo del proyecto sin cambiarlo, así que ejecútalo desde una copia de este repositorio. En tu proyecto, puedes añadir las mismas funciones al módulo y escribir las comprobaciones como pruebas.

## Solución

Archivo: [reconciliation_extensions.py](reconciliation_extensions.py).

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

### Salida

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

## Ejercicio: las predicciones

- Esta solución eligió 80.00 en la primera fuente y 95.50 en la segunda.
- **Estado:** `amount_mismatch`, porque la referencia existe en las dos y los importes son diferentes.
- **Diferencia con signo:** 80.00 - 95.50 = -15.50. Siempre es izquierda menos derecha.
- **Discrepancias:** 2, junto con `REF-002`.
- **Diferencia absoluta total:** 5.00 + 15.50 = 20.50. Los signos no se cancelan, y los registros que solo existen en un lado no entran.

## Retos de extensión

- **1. Tolerancia:** se acepta una diferencia de 0.05 y no una de 0.06. Las dos líneas de `A-1` prueban exactamente ese límite. El proyecto acepta importes de 100 dígitos, así que la comparación usa `copy_abs()`, que nunca redondea.
- **2. CSV:** la lectura termina antes de la conciliación. Una línea inválida detiene todo, porque una comparación incompleta parecería correcta.
- **3. Clave compuesta:** la referencia y el período forman un texto con `|`, que está prohibido dentro de cada parte, así que dos pares diferentes nunca dan la misma clave. Un proyecto mayor usaría una pequeña `dataclass` como clave.
- **4. Markdown:** la función recibe un informe terminado, y `reconcile()` no cambió. La barra vertical se escapa, porque separa columnas.
- **5. Elementos sin resolver:** son una selección. El informe completo todavía tiene los cuatro elementos.
- **6. Política:** un objeto con nombres y su propia comprobación sustituye a parámetros booleanos sueltos. El estado exacto no cambia, así que siempre es posible ver qué aceptó la tolerancia.
