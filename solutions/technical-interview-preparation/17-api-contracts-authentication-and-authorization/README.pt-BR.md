# Contratos de API, autenticação e autorização: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/17-api-contracts-authentication-and-authorization/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [note_access_checks.py](note_access_checks.py).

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

### Saída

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

## Onde cada etapa acontece

1. **Autenticação**, antes da rota: verificar o token e produzir uma identidade confiável. Sem ela, 401.
2. **Validação**, na entrada da rota: tamanho, JSON, campos e tipos. Se for inválido, 400.
3. **Busca do objeto**, na camada de dados: encontrar a nota pelo ID. Se não existir, 404.
4. **Autorização**, com a identidade e o objeto em mãos: comparar o dono. Se for outra pessoa, 403.
5. **Serialização**, por último: escolher os campos da resposta, e nunca devolver o objeto interno completo.

## Respostas

1. Um papel responde "estudantes podem ler notas?". Não responde "esta nota é deste estudante?". Duas pessoas com o mesmo papel passariam na verificação, e trocar o número no endereço abriria a nota de outra pessoa. A verificação precisa do dono do objeto.
2. **Teste negativo antes de uma nova política:** se as notas puderem ser compartilhadas, primeiro escreva que uma pessoa fora da lista ainda recebe 403, e só então acrescente a lista.
