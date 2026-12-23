# Task Markers and Technical Follow-up: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../comments-and-documentation/04-task-markers/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [rewritten_markers.py](rewritten_markers.py).

```python
def parse_code(raw_code: str) -> str:
    """Return a fictional product code without surrounding spaces."""
    # TODO(#128): Accept codes separated by semicolons after the import format
    # is approved. Remove this marker when the format test covers semicolons.

    # FIXME(#241): Codes such as "0042" lose their leading zeroes in the export.
    # Remove this marker when the export keeps the code as text.
    return raw_code.strip()


# NOTE: Rates are fractions: 0.15 means 15 percent.
SERVICE_RATE = 0.15


def calculate_service_fee(amount: float) -> float:
    """Return the fictional service fee for an amount."""
    # HACK(#305): The fictional provider sends negative amounts for refunds.
    # Remove abs() when the provider sends a separate refund field.
    return abs(amount) * SERVICE_RATE


print(parse_code(" 0042 "))
print(calculate_service_fee(-200.0))
```

### Output

```text
0042
30.0
```

## Decisions for each marker

- `TODO: improve parser`: the label is right, but "improve" is not an action. The new text says what to accept, when, and which test allows the removal. It needs an issue.
- `TODO(Ramon): fix leading zeroes later`: losing zeroes is a defect that already exists, so the label is `FIXME`. An issue replaces the name of a person, and "later" becomes a condition.
- `TODO: rates are fractions`: there is no work to do. It is a fact that helps the reader, so it becomes `NOTE`, without an issue or a removal condition.
- `HACK: temporary workaround`: the label can be right, but the reason, the issue and the end of "temporary" were missing.
- `XXX: check tenant isolation`: one customer could see the data of another. This must not stay as a comment: open a priority issue, write a test and block the release until it passes. For this reason it does not appear in the code above.

## Searching a project

- `git grep -nE "TODO|FIXME|HACK|XXX|NOTE"` lists the markers with file and line. The answer depends on your project; the table of a good review has one class and one reason for each marker.
- Active: the issue is open and the condition has not happened. Stale: nobody knows the reason any more, or the issue does not exist. Resolved: the condition happened, so delete the marker. Unnecessary: it repeats the code or describes a wish.
