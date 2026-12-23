# Working with Tabular Data Using `pandas`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../external-libraries/01-pandas/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [order_analysis.py](order_analysis.py).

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

### Output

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

## Extension challenges

- **`apply()`:** `paid["amount"].apply(lambda value: value * 1.1)` and `paid["amount"] * 1.1` give the same values. Prefer the second: it is shorter and works on the whole column, while `apply()` calls a Python function for each value.
- **Pivot and `melt()`:** the wide table has one column for each month, and `melt()` returns to one row for each category and month.
- **Tests:** the `assert` lines check row counts, totals and the date type. `load_orders()` checks the key, and `validate` checks the join.
- **Row count:** six orders become five without the invalid amount and four after the `paid` filter. The join keeps four. The summary has two rows, one for each category, and the long table has six, with zeros for the empty months.

## Why it works

- `errors="coerce"` turns `unknown` into a missing value, and the program shows the original row before it leaves the analysis. The failure is visible and is not counted as zero.
- `validate="many_to_one"` stops the program if a customer appears twice. Without it, the join would duplicate orders and increase the total.
- `how="left"` keeps orders with an unknown customer, so the next test can report them instead of losing them.
- `index=False` keeps the position of the rows out of the file.
