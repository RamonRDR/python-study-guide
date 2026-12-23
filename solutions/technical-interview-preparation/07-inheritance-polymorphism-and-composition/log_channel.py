class Notifier:
    def __init__(self, channel) -> None:
        self.channel = channel

    def notify(self, message: str) -> str:
        return self.channel.send(message)


class LogChannel:
    def send(self, message: str) -> str:
        return f"log: {message}"


class FakeChannel:
    def __init__(self) -> None:
        self.received: list[str] = []

    def send(self, message: str) -> str:
        self.received.append(message)
        return "fake answer"


print(Notifier(LogChannel()).notify("Ready"))

fake = FakeChannel()
print(Notifier(fake).notify("Ready"), fake.received)
