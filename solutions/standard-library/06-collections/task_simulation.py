from collections import ChainMap, Counter, deque

incoming = [
    ("T1", "email"),
    ("T2", "report"),
    ("T3", "email"),
    ("T4", "backup"),
    ("T5", "email"),
    ("T6", "report"),
    ("T7", "email"),
]

# Counter: the operation is counting by category.
by_category = Counter(category for _, category in incoming)

# deque: popleft() removes the oldest task without moving the others.
waiting = deque(task_id for task_id, _ in incoming)

# deque with maxlen: the oldest ID leaves by itself when the sixth arrives.
history: deque[str] = deque(maxlen=5)

# ChainMap: the first mapping that has the key wins, and nothing is copied.
defaults = {"retry_limit": 3, "timeout": 10}
environment = {"retry_limit": 5}
runtime: dict[str, int] = {}
settings = ChainMap(runtime, environment, defaults)

processed = []
while waiting:
    task_id = waiting.popleft()
    processed.append(task_id)
    history.append(task_id)

print("Total received:", by_category.total())
for category, amount in by_category.most_common():
    print(f"- {category}: {amount}")
print("Processed:", ", ".join(processed))
print("History:", ", ".join(history))
print("Retry limit:", settings["retry_limit"])

runtime["retry_limit"] = 1
print("Retry limit after a runtime change:", settings["retry_limit"])
