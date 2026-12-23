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
