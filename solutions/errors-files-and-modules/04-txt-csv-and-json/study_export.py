import csv
import json

FIELDS = ["topic", "score", "complete"]
BOOLEAN_TEXT = {"True": True, "False": False}

records = [
    {"topic": "files", "score": 92, "complete": True},
    {"topic": "programação, parte 1", "score": 80, "complete": True},
    {"topic": "imports", "score": 65, "complete": False},
]


def convert_row(row: dict[str, str]) -> dict[str, str | int | bool]:
    if row["complete"] not in BOOLEAN_TEXT:
        raise ValueError(f"unexpected boolean text: {row['complete']!r}")
    return {
        "topic": row["topic"],
        "score": int(row["score"]),
        "complete": BOOLEAN_TEXT[row["complete"]],
    }


with open("study.csv", "w", encoding="utf-8", newline="") as csv_file:
    writer = csv.DictWriter(csv_file, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(records)

with open("study.csv", "r", encoding="utf-8", newline="") as csv_file:
    converted = [convert_row(row) for row in csv.DictReader(csv_file)]

with open("study.json", "w", encoding="utf-8") as json_file:
    json.dump(converted, json_file, ensure_ascii=False, indent=2)

with open("study.json", "r", encoding="utf-8") as json_file:
    loaded = json.load(json_file)

print("Same data:", loaded == records)
for record in loaded:
    if record["score"] >= 80:
        print(record["topic"])
