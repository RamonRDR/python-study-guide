# Contratos de API, autenticación y autorización: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/17-api-contracts-authentication-and-authorization/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [note_access_checks.py](note_access_checks.py).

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

### Salida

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

## Dónde ocurre cada paso

1. **Autenticación**, antes de la ruta: verificar el token y producir una identidad fiable. Sin ella, 401.
2. **Validación**, en la entrada de la ruta: tamaño, JSON, campos y tipos. Si es inválido, 400.
3. **Búsqueda del objeto**, en la capa de datos: encontrar la nota por su ID. Si no existe, 404.
4. **Autorización**, con la identidad y el objeto en la mano: comparar el propietario. Si es otra persona, 403.
5. **Serialización**, al final: elegir los campos de la respuesta, y nunca devolver el objeto interno completo.

## Respuestas

1. Un rol responde "¿los estudiantes pueden leer notas?". No responde "¿esta nota es de este estudiante?". Dos personas con el mismo rol pasarían la comprobación, y cambiar el número en la dirección abriría la nota de otra persona. La comprobación necesita al propietario del objeto.
2. **Prueba negativa antes de una nueva política:** si las notas se pueden compartir, primero escribe que una persona fuera de la lista todavía recibe 403, y solo entonces añade la lista.
