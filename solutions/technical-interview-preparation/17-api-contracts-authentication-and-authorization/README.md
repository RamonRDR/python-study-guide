# API Contracts, Authentication and Authorization: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/17-api-contracts-authentication-and-authorization/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [note_access_checks.py](note_access_checks.py).

```python
def validate_title(payload: object) -> str:
    if not isinstance(payload, dict) or set(payload) != {"title"}:
        raise ValueError("expected exactly the title field")
    title = payload["title"]
    if not isinstance(title, str) or not 1 <= len(title.strip()) <= 80:
        raise ValueError("title must contain 1 to 80 characters after trimming")
    return title.strip()


def read_note(principal: str | None, note_id: int, notes: dict[int, tuple[str, str]]) -> tuple:
    if principal is None:
        return 401, {"error": "authentication required"}
    note = notes.get(note_id)
    if note is None:
        return 404, {"error": "not found"}
    owner, text = note
    if principal != owner:
        return 403, {"error": "forbidden"}
    return 200, {"text": text}


notes = {1: ("learner-a", "private draft")}
cases = [
    ("anonymous", None, 1, 401),
    ("owner", "learner-a", 1, 200),
    ("other person", "learner-b", 1, 403),
    ("missing note", "learner-a", 9, 404),
    ("anonymous, missing note", None, 9, 401),
]
for name, principal, note_id, expected in cases:
    status, content = read_note(principal, note_id, notes)
    assert status == expected
    assert status == 200 or "private draft" not in str(content)
    print(f"{name}: {status}")

for payload in (None, [], {}, {"title": 1}, {"title": "  "}, {"title": "a" * 81}):
    try:
        validate_title(payload)
    except ValueError as error:
        print("Rejected:", error)
    else:
        raise AssertionError(payload)
for payload in ({"title": "a" * 80}, {"title": "  SQL  "}):
    print("Accepted length:", len(validate_title(payload)))

try:
    validate_title({"title": "SQL", "owner": "learner-b"})
except ValueError as error:
    print("Client-supplied owner:", error)
```

### Output

```text
anonymous: 401
owner: 200
other person: 403
missing note: 404
anonymous, missing note: 401
Rejected: expected exactly the title field
Rejected: expected exactly the title field
Rejected: expected exactly the title field
Rejected: title must contain 1 to 80 characters after trimming
Rejected: title must contain 1 to 80 characters after trimming
Rejected: title must contain 1 to 80 characters after trimming
Accepted length: 80
Accepted length: 3
Client-supplied owner: expected exactly the title field
```

## Where each step occurs

1. **Authentication**, before the route: verify the token and produce a trusted identity. Without it, 401.
2. **Validation**, at the entrance of the route: size, JSON, fields and types. If invalid, 400.
3. **Object lookup**, in the data layer: find the note by its ID. If it does not exist, 404.
4. **Authorization**, with the identity and the object in hand: compare the owner. If it is another person, 403.
5. **Serialization**, last: choose the fields of the answer, and never return the complete internal object.

## Answers

1. A role answers "can learners read notes?". It does not answer "is this note of this learner?". Two people with the same role would pass the test, and changing the number in the address would open the note of another person. The check needs the owner of the object.
2. **Negative test before a new policy:** if notes can be shared, first write that a person outside the list still receives 403, and only then add the list.
