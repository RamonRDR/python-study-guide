from concurrent.futures import ThreadPoolExecutor
from threading import Lock


def count_updates(workers: int, updates: int) -> int:
    if type(workers) is not int or workers < 1:
        raise ValueError("workers must be a positive integer")
    if type(updates) is not int or updates < 0:
        raise ValueError("updates must be a nonnegative integer")

    count = 0
    lock = Lock()

    def increment_many() -> None:
        nonlocal count
        for _ in range(updates):
            with lock:
                count += 1

    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(increment_many) for _ in range(workers)]
        for future in futures:
            future.result()
    return count


print("4 x 250:", count_updates(4, 250))
print("4 x 0:", count_updates(4, 0))
for workers, updates in ((0, 1), (1, -1), (2.0, 1), (1, True)):
    try:
        count_updates(workers, updates)
    except ValueError as error:
        print((workers, updates), "rejected:", error)
