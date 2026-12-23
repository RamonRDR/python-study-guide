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
