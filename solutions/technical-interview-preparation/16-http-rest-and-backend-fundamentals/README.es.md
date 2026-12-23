# HTTP, REST y fundamentos de backend: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/16-http-rest-and-backend-fundamentals/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [lesson_route.py](lesson_route.py).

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

### Salida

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

## El contrato de /lessons/42

- **`GET`** lee la lección: 200 con la lección, o 404.
- **`PUT`** sustituye la lección completa: 200 con el contenido nuevo o 204 sin contenido, y 400 para datos inválidos. Para una lección que no existe, este contrato devuelve 404. Otra API puede crearla y devolver 201: escribe la decisión.
- **`DELETE`** elimina la lección: 204, o 404 cuando ya no existe.
- **Cualquier otro método:** 405, con la cabecera `Allow: GET, PUT, DELETE`.

## Por qué funciona

- El programa es una simulación sin red, como el ejemplo de la lección. El cuerpo es un texto simple para que sea corto.

## Respuestas

1. Idempotente habla del efecto en el servidor, y no de la respuesta. El primer `DELETE` elimina la lección y devuelve 204. El segundo no encuentra nada y devuelve 404. Después de una o dos solicitudes, el estado es el mismo: la lección no existe. Así que el cliente puede repetirla después de una respuesta perdida y tratar 404 como "ya eliminada".
