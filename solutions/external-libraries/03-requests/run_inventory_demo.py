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
