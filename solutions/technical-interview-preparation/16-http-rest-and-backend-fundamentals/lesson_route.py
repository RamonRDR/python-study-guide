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
