# HTTP, REST e fundamentos de backend: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/16-http-rest-and-backend-fundamentals/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [lesson_route.py](lesson_route.py).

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

### Saída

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

## O contrato de /lessons/42

- **`GET`** lê a aula: 200 com a aula, ou 404.
- **`PUT`** substitui a aula inteira: 200 com o novo conteúdo ou 204 sem conteúdo, e 400 para dados inválidos. Para uma aula que não existe, este contrato devolve 404. Outra API pode criá-la e devolver 201: escreva a escolha.
- **`DELETE`** remove a aula: 204, ou 404 quando ela já não existe.
- **Qualquer outro método:** 405, com o cabeçalho `Allow: GET, PUT, DELETE`.

## Por que funciona

- O programa é uma simulação sem rede, como o exemplo da aula. O corpo é um texto simples para ficar curto.

## Respostas

1. Idempotente fala do efeito no servidor, e não da resposta. O primeiro `DELETE` remove a aula e devolve 204. O segundo não encontra nada e devolve 404. Depois de uma ou duas requisições, o estado é o mesmo: a aula não existe. Então o cliente pode repetir depois de uma resposta perdida e tratar 404 como "já removida".
