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
