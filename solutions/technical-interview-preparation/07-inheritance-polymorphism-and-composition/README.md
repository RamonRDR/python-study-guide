# Inheritance, Polymorphism and Composition: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/07-inheritance-polymorphism-and-composition/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [log_channel.py](log_channel.py).

```python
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
```

### Output

```text
log: Ready
fake answer ['Ready']
```

## Why it works

- `Notifier` is equal to the one of the lesson. It knows only that the channel has `send()`, so a new channel needs no change in it.
- **The contract:** `send()` receives one text and returns one text. A channel that returned `None`, or asked for a second mandatory argument, would break the notifier even if it had the right name.
- The fake keeps what it received. The test proves that the notifier delivered the message and returned the answer of the channel, without sending anything.

## Answers

1. **Inheritance is right** when the new type can replace the other in every place. `InvalidQuantity(ValueError)` is an example: every code that handles a `ValueError` can handle it.
2. **Composition is simpler** when an object only uses another. The notifier is not a channel. It has one, and you can change the channel without creating a new notifier class.
