# Concurrency, Parallelism and the GIL: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/14-concurrency-parallelism-and-the-gil/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [counter_checks.py](counter_checks.py).

```python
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
```

### Output

```text
4 x 250: 1000
4 x 0: 0
(0, 1) rejected: workers must be a positive integer
(1, -1) rejected: updates must be a nonnegative integer
(2.0, 1) rejected: workers must be a positive integer
(1, True) rejected: updates must be a nonnegative integer
```

## Why it works

- `future.result()` waits for each worker and raises its exception, if there is one. Without it, a failure in a thread could pass without notice.

## Answers

1. `count += 1` reads, adds and writes. Without a lock, two threads can read the same value, and one update is lost. This depends on when the system changes from one thread to the other, so a hundred correct executions only say that the bad moment did not occur yet.
2. The lock lets only one thread update at a time, so there is no gain of speed here, and there is the cost of the lock. The example shows a correct total. To speak about speed, measure a real task and compare it with a version without threads.
