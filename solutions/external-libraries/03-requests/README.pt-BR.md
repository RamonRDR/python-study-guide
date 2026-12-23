# Consumindo APIs HTTP com `requests`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../external-libraries/03-requests/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [inventory_client.py](inventory_client.py).

```python
from collections.abc import Iterator
from typing import Any

import requests

TIMEOUT = (3.05, 10)  # seconds to connect, seconds to wait for data


class InventoryError(Exception):
    """Report any failure of the inventory API."""


def read_item(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise InventoryError("an item must be an object")
    item_id, name = data.get("id"), data.get("name")
    if isinstance(item_id, bool) or not isinstance(item_id, int) or not isinstance(name, str):
        raise InventoryError("an item needs an integer id and a string name")
    return data


class InventoryClient:
    def __init__(self, base_url: str, token: str | None = None) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers["Accept"] = "application/json"
        if token is not None:
            # The client never logs headers, so this value stays out of the logs.
            self.session.headers["Authorization"] = f"Bearer {token}"

    def __enter__(self) -> "InventoryClient":
        return self

    def __exit__(self, *_: object) -> None:
        self.session.close()

    def _request(self, method: str, path: str, **options: Any) -> Any:
        try:
            response = self.session.request(
                method, self.base_url + path, timeout=TIMEOUT, **options
            )
            response.raise_for_status()
            if response.status_code == 204:
                return None
            return response.json()
        except requests.HTTPError as error:
            status = error.response.status_code
            raise InventoryError(f"{method} {path}: status {status}") from error
        except requests.JSONDecodeError as error:
            raise InventoryError(f"{method} {path}: the body is not valid JSON") from error
        except requests.RequestException as error:
            raise InventoryError(f"{method} {path}: the request failed") from error

    def get_item(self, item_id: int) -> dict[str, Any]:
        return read_item(self._request("GET", f"/items/{item_id}"))

    def list_items(self, status: str, limit: int = 2) -> Iterator[dict[str, Any]]:
        """Yield every item. The end is the page whose next_page is null."""
        page: int | None = 1
        while page is not None:
            query = {"status": status, "limit": limit, "page": page}
            data = self._request("GET", "/items", params=query)
            if not isinstance(data, dict) or not isinstance(data.get("items"), list):
                raise InventoryError("a page needs a list of items")
            yield from (read_item(item) for item in data["items"])

            next_page = data.get("next_page")
            if next_page is not None and next_page != page + 1:
                raise InventoryError("next_page must be the following page or null")
            page = next_page

    def create_item(self, name: str, idempotency_key: str) -> dict[str, Any]:
        headers = {"Idempotency-Key": idempotency_key}
        return read_item(self._request("POST", "/items", json={"name": name}, headers=headers))

    def delete_item(self, item_id: int) -> None:
        self._request("DELETE", f"/items/{item_id}")
```

Arquivo: [demo_server.py](demo_server.py).

```python
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from urllib.parse import parse_qs, urlsplit


class InventoryHandler(BaseHTTPRequestHandler):
    """Fictional API. The paths /items/429 and /items/500 simulate failures."""

    def reply(self, status: int, body: object = None) -> None:
        data = b"" if body is None else json.dumps(body).encode()
        self.send_response(status)
        if status != 204:
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        url = urlsplit(self.path)
        if url.path == "/items":
            query = parse_qs(url.query)
            page, limit = int(query["page"][0]), int(query["limit"][0])
            found = [item for item in self.server.items if item["status"] == query["status"][0]]
            end = page * limit
            next_page = page + 1 if end < len(found) else None
            self.reply(200, {"items": found[end - limit : end], "next_page": next_page})
        elif url.path == "/items/429":
            self.reply(429, {"error": "too many requests"})
        elif url.path == "/items/500":
            self.send_response(200)
            self.send_header("Content-Length", "8")
            self.end_headers()
            self.wfile.write(b'{"id": 5')
        else:
            matches = [item for item in self.server.items if url.path == f"/items/{item['id']}"]
            if matches:
                self.reply(200, matches[0])
            else:
                self.reply(404, {"error": "not found"})

    def do_POST(self) -> None:
        name = json.loads(self.rfile.read(int(self.headers["Content-Length"])))["name"]
        key = self.headers["Idempotency-Key"]
        if key not in self.server.created:
            item = {"id": len(self.server.items) + 1, "name": name, "status": "active"}
            self.server.items.append(item)
            self.server.created[key] = item
        self.reply(201, self.server.created[key])

    def do_DELETE(self) -> None:
        self.reply(204)

    def log_message(self, *_: object) -> None:
        """Keep the terminal clean."""


def create_server() -> ThreadingHTTPServer:
    server = ThreadingHTTPServer(("127.0.0.1", 0), InventoryHandler)
    server.items = [
        {"id": 1, "name": "keyboard", "status": "active"},
        {"id": 2, "name": "monitor", "status": "active"},
        {"id": 3, "name": "old printer", "status": "retired"},
        {"id": 4, "name": "mouse", "status": "active"},
    ]
    server.created = {}
    return server
```

Arquivo: [run_inventory_demo.py](run_inventory_demo.py).

```python
from threading import Thread

from demo_server import create_server
from inventory_client import InventoryClient, InventoryError


def show_failure(client: InventoryClient, item_id: int) -> None:
    try:
        client.get_item(item_id)
    except InventoryError as error:
        print(f"{error} (cause: {type(error.__cause__).__name__})")


def main() -> None:
    server = create_server()
    Thread(target=server.serve_forever, daemon=True).start()
    try:
        address = f"http://127.0.0.1:{server.server_port}"
        with InventoryClient(address, token="fictional-token") as client:
            client.session.trust_env = False  # the local server needs no proxy
            print("Active:", [item["name"] for item in client.list_items("active")])

            first = client.create_item("webcam", idempotency_key="request-1")
            repeated = client.create_item("webcam", idempotency_key="request-1")
            print("Created:", first["id"], "| same item after a repeat:", first == repeated)
            print("Deleted, 204:", client.delete_item(3))

            for item_id in (999, 429, 500):
                show_failure(client, item_id)
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
```

### Saída · run_inventory_demo.py

```text
Active: ['keyboard', 'monitor', 'mouse']
Created: 5 | same item after a repeat: True
Deleted, 204: None
GET /items/999: status 404 (cause: HTTPError)
GET /items/429: status 429 (cause: HTTPError)
GET /items/500: the body is not valid JSON (cause: JSONDecodeError)
```

## O que repetir

- **Repita, com limite e espera crescente:** `GET` depois de uma falha de conexão, `429`, `502`, `503` ou `504`. Ler de novo não muda nada. Com `429`, respeite `Retry-After`.
- **Repita só com a mesma chave de idempotência:** `POST`. A primeira requisição pode ter funcionado mesmo que a resposta tenha se perdido. A demonstração a envia duas vezes e o servidor cria um item.
- **Não repita:** `400`, `401`, `403`, `404` ou JSON inválido. A mesma requisição dá a mesma resposta até alguém corrigi-la.

## Desafios de extensão

- **Exportação:** use `stream=True`, grave `iter_content()` em um arquivo temporário na pasta de destino e chame `os.replace()` só depois do último bloco. Uma falha nunca deixa um arquivo final incompleto.
- **Repetição automática:** monte um `HTTPAdapter` com `Retry(total=3, backoff_factor=0.5, status_forcelist=[429, 502, 503, 504], allowed_methods={"GET"})`.
- **Tempos:** registre o método, o caminho, o status, `response.elapsed` e um ID de correlação criado com `uuid4()`. Envie o mesmo ID em um cabeçalho.
- **Requisição preparada:** `session.prepare_request(requests.Request("GET", url))` mostra os cabeçalhos finais. Esconda `Authorization` antes de imprimi-los.
- **Modelo de dados:** crie uma `dataclass` imutável com `id` e `name`, e faça `read_item()` devolvê-la depois das conferências.

## Por que funciona

- Execute `python run_inventory_demo.py`, com os três arquivos na mesma pasta. A porta `0` pede ao sistema uma porta livre.
- O status é conferido antes do JSON. Uma página de erro pode nem ser JSON, e um `204` não tem corpo, então nunca chega a `response.json()`.
- Quem chama trata uma só exceção, `InventoryError`, e `from error` mantém a causa, que a demonstração imprime.
- A paginação termina quando `next_page` é `null`. O cliente também recusa uma página repetida, porque um servidor com defeito poderia prendê-lo em um laço.
