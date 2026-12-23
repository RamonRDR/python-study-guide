# External Libraries: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `dataframe-labeled-table`

A pandas DataFrame is a two-dimensional table with labeled rows and columns.

**Answer:** true

**Why:** Different columns may hold different dtypes; both axes have labels.

**Lesson:** [pandas: Working with Tabular Data](../../../external-libraries/01-pandas/README.md)

## `pandas-label-selection`

Fill \_\_\_\_ with the pandas accessor for label-based row and column selection. Enter its name alone.

```python
import pandas as pd
table = pd.DataFrame({"amount": [10, 20]}, index=["x", "y"])
value = table.____["y", "amount"]
```

**Answer:** `loc`

**Why:** loc uses row and column labels, while iloc uses positions.

**Lesson:** [pandas: Working with Tabular Data](../../../external-libraries/01-pandas/README.md)

## `pandas-merge-cardinality`

Orders may repeat customer\_id, but customers must contain exactly one row per key. Which merge validation detects duplicate right-side keys while allowing repeated orders?

- validate="one\_to\_one"
- validate="one\_to\_many"
- validate="many\_to\_many"
- validate="many\_to\_one"

**Answer:** validate="many\_to\_one"

**Why:** many\_to\_one allows repeated left keys and checks right-key uniqueness. It does not guarantee every left key matches.

**Lesson:** [pandas: Working with Tabular Data](../../../external-libraries/01-pandas/README.md)

## `openpyxl-formula-not-engine`

Writing an Excel SUM formula through openpyxl automatically calculates its current result in Python.

**Answer:** false

**Why:** openpyxl reads and writes formulas but is not an Excel calculation engine.

**Lesson:** [openpyxl: Automating Excel Workbooks](../../../external-libraries/02-openpyxl/README.md)

## `openpyxl-xlsx-format`

Which workbook extension is within openpyxl's supported Office Open XML formats?

- xls
- xlsx
- xlsb
- csv

**Answer:** xlsx

**Why:** xlsx is an Office Open XML workbook format; legacy xls and xlsb require different tools.

**Lesson:** [openpyxl: Automating Excel Workbooks](../../../external-libraries/02-openpyxl/README.md)

## `requests-explicit-timeout`

Requests has no timeout by default when one is not explicitly supplied.

**Answer:** true

**Why:** Supply a timeout appropriate for the operation to avoid indefinite waits for network activity.

**Lesson:** [requests: Consuming HTTP APIs](../../../external-libraries/03-requests/README.md)

## `requests-json-not-success`

A server responds HTTP 404 with a valid JSON error body. response.json() succeeds. What follows?

- The request succeeded because JSON parsed.
- Check the HTTP status separately.
- A 404 cannot have JSON.
- JSON parsing retries the request.

**Answer:** Check the HTTP status separately.

**Why:** JSON parsing and HTTP success are separate checks. The 404 is still an HTTP failure for a request requiring success.

**Lesson:** [requests: Consuming HTTP APIs](../../../external-libraries/03-requests/README.md)

## `pytest-collect-only`

A CI job is green but an expected test appears missing. Which command lists collected tests without executing them?

- python -m pytest -q
- python -m pytest
- python -m pytest --collect-only
- python -m pytest -x

**Answer:** python -m pytest --collect-only

**Why:** The --collect-only option exposes collection without running the tests.

**Lesson:** [pytest: Engineering Automated Tests](../../../external-libraries/04-pytest/README.md)
