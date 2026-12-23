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
