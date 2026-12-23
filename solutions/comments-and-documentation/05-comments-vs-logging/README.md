# Comments versus Logging in Python: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../comments-and-documentation/05-comments-vs-logging/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [import_customers.py](import_customers.py).

```python
import logging
import sys

logger = logging.getLogger(__name__)

# The fictional rate comes from a yearly regulation, so it changes only
# with a new program version.
TAX_RATE = 0.2


def import_customers(file_name: str, rows: list[dict[str, str]]) -> int:
    """Return how many fictional customers were imported."""
    if not rows:
        raise ValueError(f"no rows in {file_name}")

    logger.info("Import started: file=%s rows=%d", file_name, len(rows))
    imported = 0
    for row_number, row in enumerate(rows, start=1):
        if not row.get("customer_id"):
            logger.warning("Row skipped: file=%s row=%d reason=missing_id", file_name, row_number)
            continue
        imported += 1
        logger.debug("Row imported: file=%s row=%d", file_name, row_number)
    return imported


def run(level: int) -> None:
    """Import the same rows with one logging level."""
    logging.getLogger().setLevel(level)
    print("Level:", logging.getLevelName(level))
    rows = [{"customer_id": "C-1"}, {"customer_id": ""}]
    print("Imported customers:", import_customers("customers.csv", rows))


if __name__ == "__main__":
    logging.basicConfig(stream=sys.stdout, format="%(levelname)s %(message)s")
    run(logging.DEBUG)
    run(logging.WARNING)
    try:
        import_customers("empty.csv", [])
    except ValueError as error:
        print("The import could not run:", error)
```

### Output

```text
Level: DEBUG
INFO Import started: file=customers.csv rows=2
DEBUG Row imported: file=customers.csv row=1
WARNING Row skipped: file=customers.csv row=2 reason=missing_id
Imported customers: 1
Level: WARNING
WARNING Row skipped: file=customers.csv row=2 reason=missing_id
Imported customers: 1
The import could not run: no rows in empty.csv
```

## Decisions for each line

- `# The job started at runtime.` is a fact of one execution, useful to the person who operates the program. It becomes `logger.info`, with the file and the number of rows.
- `# TODO: print every processed customer.` should be removed. Printing every customer exposes personal data and floods the output. When the detail is useful, `logger.debug` records only the row number.
- `print(f"Could not import {file_name}")` hides a failure. The function raises an exception, because it cannot do its work, and the program that calls it decides what to show to the user.
- `logger.info("The tax rate is fixed by regulation.")` is stable reasoning, not an event. It becomes a comment next to the constant.
- `logger.error("Customer password=%s", password)` should be removed at once: a password never goes to a log. If it already ran, change the password and clean the stored logs.

## Why it works

- With the level `DEBUG`, all the records appear. With `WARNING`, only the skipped row appears. The result of the function is the same: the level changes what is recorded, not what the program does.
- A missing ID is a `WARNING` because the import recovers and continues. An empty file is an exception because there is nothing to continue.
