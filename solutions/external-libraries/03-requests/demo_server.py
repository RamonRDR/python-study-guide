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
