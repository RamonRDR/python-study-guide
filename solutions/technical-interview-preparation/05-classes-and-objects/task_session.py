class TaskSession:
    def __init__(self, topic: str) -> None:
        self.topic = topic
        self.completed = 0

    def complete(self, amount: int) -> None:
        if type(amount) is not int:
            raise TypeError("amount must be an integer")
        if amount < 0:
            raise ValueError("amount cannot be negative")
        self.completed += amount


python = TaskSession("Python")
sql = TaskSession("SQL")
python.complete(3)
print(python.topic, python.completed)
print(sql.topic, sql.completed)

for amount in (-1, 2.5, True):
    try:
        python.complete(amount)
    except (TypeError, ValueError) as error:
        print(f"{amount} rejected: {error}. Total: {python.completed}")
