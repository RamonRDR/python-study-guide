# Trabajando con Datos Tabulares Usando `pandas`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../external-libraries/01-pandas/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [order_analysis.py](order_analysis.py).

```python
from io import StringIO

import pandas as pd

ORDERS = """order_id,customer_id,date,status,category,amount
0001,010,2026-01-05,paid,books,40.00
0002,020,2026-01-18,paid,games,60.00
0003,010,2026-02-02,cancelled,books,25.00
0004,030,2026-02-09,paid,books,80.00
0005,020,2026-02-20,paid,games,unknown
0006,030,2026-03-01,paid,games,30.00
"""
CUSTOMERS = """customer_id,name
010,Mina
020,Noah
030,Lia
"""
REQUIRED = ["order_id", "customer_id", "date", "status", "category", "amount"]


def load_orders(source: StringIO) -> pd.DataFrame:
    # Everything enters as text, so 0001 keeps its zeros.
    orders = pd.read_csv(source, dtype="str")
    missing = [column for column in REQUIRED if column not in orders.columns]
    if missing:
        raise ValueError(f"missing columns: {missing}")
    if orders["order_id"].duplicated().any():
        raise ValueError("order_id must be unique")
    orders["date"] = pd.to_datetime(orders["date"], format="%Y-%m-%d")
    return orders


def split_by_amount(orders: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return the orders with a numeric amount and the original rows of the others."""
    amount = pd.to_numeric(orders["amount"], errors="coerce")
    invalid = amount.isna()
    return orders.assign(amount=amount)[~invalid], orders[invalid]


def summarize(paid: pd.DataFrame) -> pd.DataFrame:
    summary = paid.groupby("category", as_index=False).agg(
        total=("amount", "sum"), mean=("amount", "mean"), transactions=("order_id", "count")
    )
    return summary.sort_values(["total", "category"], ascending=[False, True])


orders = load_orders(StringIO(ORDERS))
valid, rejected = split_by_amount(orders)
print("Rows with an invalid amount:")
print(rejected[["order_id", "amount"]].to_string(index=False))
print("Missing values by column after the conversion:")
converted = orders.assign(amount=pd.to_numeric(orders["amount"], errors="coerce"))
print(converted.isna().sum().to_string())

paid = valid[valid["status"] == "paid"]
paid = paid.assign(month=paid["date"].dt.strftime("%Y-%m"))

customers = pd.read_csv(StringIO(CUSTOMERS), dtype="str")
report = paid.merge(customers, on="customer_id", how="left", validate="many_to_one")
if report["name"].isna().any():
    raise ValueError("an order has an unknown customer")
report = report.sort_values("order_id")
print(report[["order_id", "name", "month", "category", "amount"]].to_string(index=False))

summary = summarize(paid)
summary.to_csv("category_summary.csv", index=False, float_format="%.2f")
with open("category_summary.csv", encoding="utf-8") as saved:
    print(saved.read().strip())

wide = paid.pivot_table(
    index="category", columns="month", values="amount", aggfunc="sum", fill_value=0
)
print(wide.reset_index().to_string(index=False))
long = wide.reset_index().melt(id_vars="category", var_name="month", value_name="total")

assert len(orders) == len(valid) + len(rejected)
assert len(report) == len(paid)
assert summary["total"].sum() == paid["amount"].sum() == long["total"].sum()
assert pd.api.types.is_datetime64_any_dtype(orders["date"])
print("Checks passed")
```

### Salida

```text
Rows with an invalid amount:
order_id  amount
    0005 unknown
Missing values by column after the conversion:
order_id       0
customer_id    0
date           0
status         0
category       0
amount         1
order_id name   month category  amount
    0001 Mina 2026-01    books    40.0
    0002 Noah 2026-01    games    60.0
    0004  Lia 2026-02    books    80.0
    0006  Lia 2026-03    games    30.0
category,total,mean,transactions
books,120.00,60.00,2
games,90.00,45.00,2
category  2026-01  2026-02  2026-03
   books     40.0     80.0      0.0
   games     60.0      0.0     30.0
Checks passed
```

## Retos de extensión

- **`apply()`:** `paid["amount"].apply(lambda value: value * 1.1)` y `paid["amount"] * 1.1` dan los mismos valores. Prefiere la segunda: es más corta y trabaja sobre la columna entera, mientras que `apply()` llama a una función Python para cada valor.
- **Pivot y `melt()`:** la tabla ancha tiene una columna para cada mes, y `melt()` vuelve a una fila para cada categoría y mes.
- **Pruebas:** las líneas `assert` comprueban el número de filas, los totales y el tipo de la fecha. `load_orders()` comprueba la clave, y `validate` comprueba la unión.
- **Número de filas:** seis pedidos pasan a cinco sin el importe inválido y a cuatro después del filtro `paid`. La unión conserva cuatro. El resumen tiene dos filas, una por categoría, y la tabla larga tiene seis, con ceros en los meses vacíos.

## Por qué funciona

- `errors="coerce"` convierte `unknown` en un valor ausente, y el programa muestra la fila original antes de que salga del análisis. El fallo es visible y no se cuenta como cero.
- `validate="many_to_one"` detiene el programa si un cliente aparece dos veces. Sin él, la unión duplicaría pedidos y aumentaría el total.
- `how="left"` conserva pedidos con un cliente desconocido, así que la comprobación siguiente puede informarlos en vez de perderlos.
- `index=False` deja la posición de las filas fuera del archivo.
