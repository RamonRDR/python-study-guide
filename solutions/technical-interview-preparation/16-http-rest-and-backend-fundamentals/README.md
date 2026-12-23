# HTTP, REST and Backend Fundamentals: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/16-http-rest-and-backend-fundamentals/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [lesson_route.py](lesson_route.py).

```python
def route(method: str, path: str, lessons: dict[int, str], body: str | None = None) -> tuple:
    prefix, _, text_id = path.rpartition("/")
    lesson_id = int(text_id) if text_id.isascii() and text_id.isdigit() else None
    if prefix != "/lessons" or lesson_id is None:
        return 404, {}, {"error": "not found"}
    if method not in ("GET", "PUT", "DELETE"):
        return 405, {"Allow": "GET, PUT, DELETE"}, {"error": "method not allowed"}
    if lesson_id not in lessons:
        return 404, {}, {"error": "not found"}
    if method == "GET":
        return 200, {}, {"id": lesson_id, "title": lessons[lesson_id]}
    if method == "DELETE":
        del lessons[lesson_id]
        return 204, {}, None
    if not body:
        return 400, {}, {"error": "title is required"}
    lessons[lesson_id] = body
    return 200, {}, {"id": lesson_id, "title": body}


lessons = {42: "HTTP"}
requests = [
    ("GET", "/lessons/42", None),
    ("PUT", "/lessons/42", "HTTP basics"),
    ("PUT", "/lessons/42", "HTTP basics"),
    ("PUT", "/lessons/42", None),
    ("POST", "/lessons/42", None),
    ("DELETE", "/lessons/42", None),
    ("DELETE", "/lessons/42", None),
    ("GET", "/other", None),
]
for method, path, body in requests:
    status, headers, content = route(method, path, lessons, body)
    print(method, path, status, headers, content)
print("Lessons:", lessons)
```

### Output

```text
GET /lessons/42 200 {} {'id': 42, 'title': 'HTTP'}
PUT /lessons/42 200 {} {'id': 42, 'title': 'HTTP basics'}
PUT /lessons/42 200 {} {'id': 42, 'title': 'HTTP basics'}
PUT /lessons/42 400 {} {'error': 'title is required'}
POST /lessons/42 405 {'Allow': 'GET, PUT, DELETE'} {'error': 'method not allowed'}
DELETE /lessons/42 204 {} None
DELETE /lessons/42 404 {} {'error': 'not found'}
GET /other 404 {} {'error': 'not found'}
Lessons: {}
```

## The contract of /lessons/42

- **`GET`** reads the lesson: 200 with the lesson, or 404.
- **`PUT`** replaces the complete lesson: 200 with the new content or 204 without content, and 400 for invalid data. For a lesson that does not exist, this contract returns 404. Another API may create it and return 201: write the choice.
- **`DELETE`** removes the lesson: 204, or 404 when it no longer exists.
- **Any other method:** 405, with the header `Allow: GET, PUT, DELETE`.

## Why it works

- The program is a simulation without network, like the example of the lesson. The body is a simple text to keep it short.

## Answers

1. Idempotent speaks of the effect on the server, and not of the answer. The first `DELETE` removes the lesson and returns 204. The second finds nothing and returns 404. After one or two requests, the state is the same: the lesson does not exist. So the client can repeat it after a lost answer and treat 404 as "already removed".
