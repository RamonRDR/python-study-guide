import csv
from io import StringIO

FIELDS = ["name", "score", "status"]
STATUSES = {"complete", "review"}


def decode_results(text: str) -> list[dict[str, str | int]]:
    reader = csv.DictReader(StringIO(text, newline=""), strict=True)
    header = reader.fieldnames or []
    if len(set(header)) != len(header):
        raise ValueError("duplicate header name")
    if header != FIELDS:
        raise ValueError(f"the header must be {','.join(FIELDS)}")

    records: list[dict[str, str | int]] = []
    for number, row in enumerate(reader, start=1):
        if None in row:
            raise ValueError(f"record {number}: extra field")
        if None in row.values():
            raise ValueError(f"record {number}: missing field")

        # Policy: outer spaces of the name are not significant.
        name = row["name"].strip()
        if not name:
            raise ValueError(f"record {number}: empty name")
        try:
            score = int(row["score"])
        except ValueError as error:
            raise ValueError(f"record {number}: score is not an integer") from error
        if not 0 <= score <= 100:
            raise ValueError(f"record {number}: score is outside 0 to 100")
        if row["status"] not in STATUSES:
            raise ValueError(f"record {number}: unknown status")
        records.append({"name": name, "score": score, "status": row["status"]})
    return records


def encode_results(records: list[dict[str, str | int]]) -> str:
    output = StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, extrasaction="raise", lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return output.getvalue()


cases = {
    "valid rows": "name,score,status\nMina,90,complete\nNoah,45,review\n",
    "wrong header order": "score,name,status\n90,Mina,complete\n",
    "duplicate header": "name,name,status\nMina,Mina,complete\n",
    "extra field": "name,score,status\nMina,90,complete,extra\n",
    "missing field": "name,score,status\nMina,90\n",
    "score = text": "name,score,status\nMina,high,complete\n",
    "score = 101": "name,score,status\nMina,101,complete\n",
    "unknown status": "name,score,status\nMina,90,done\n",
    "comma": 'name,score,status\n"Lee, Mina",90,complete\n',
    "embedded newline": 'name,score,status\n"Mina\nLee",90,complete\n',
}

for name, text in cases.items():
    try:
        records = decode_results(text)
    except ValueError as error:
        print(f"{name}: rejected, {error}")
    else:
        print(f"{name}: accepted, same text again: {encode_results(records) == text}")

try:
    encode_results([{"name": "Mina", "score": 90, "status": "review", "note": "?"}])
except ValueError as error:
    print("unexpected key: rejected,", error)
