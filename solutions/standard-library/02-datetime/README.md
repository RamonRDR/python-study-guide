# Working with Dates and Time Calculations Using `datetime`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../standard-library/02-datetime/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [schedule_shift.py](schedule_shift.py).

```python
from datetime import UTC, datetime, timedelta, timezone

SOURCE_ZONE = timezone(timedelta(hours=-3))

parsed = datetime.strptime("2026-10-15 09:30", "%Y-%m-%d %H:%M")
start = parsed.replace(tzinfo=SOURCE_ZONE)
duration = timedelta(days=2, hours=4)

local_end = start + duration
utc_end = local_end.astimezone(UTC)

print("Local:", local_end.isoformat())
print("UTC:", utc_end.isoformat())
print("Duration in seconds:", duration.total_seconds())
print("Formatted UTC:", utc_end.strftime("%Y-%m-%d %H:%M"))
print("Same instant:", local_end == utc_end)
```

### Output

```text
Local: 2026-10-17T13:30:00-03:00
UTC: 2026-10-17T16:30:00+00:00
Duration in seconds: 187200.0
Formatted UTC: 2026-10-17 16:30
Same instant: True
```

## Why it works

- `09:30` plus 4 hours is `13:30`, two days later. In UTC it is three hours later on the clock: `16:30`.
- The last line is `True`: the two objects show different clocks for the same instant.

## Answers

1. `parsed` is naive, because the text has no offset. `start`, `local_end` and `utc_end` are aware. `duration` is a `timedelta`, so the question does not apply to it.
2. `replace()` only attaches the label and keeps 09:30, which is right because we know that the text used this offset. To convert, the clock must change, and `astimezone()` does that.
3. `.seconds` ignores the days: here it is 14400, only the 4 hours. The complete duration is 187200.
4. A zone is a history of rules. São Paulo used daylight saving time until 2019 and could use it again. `ZoneInfo("America/Sao_Paulo")` knows these rules; a fixed offset does not.
