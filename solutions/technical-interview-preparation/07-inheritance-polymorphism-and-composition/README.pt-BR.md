# Herança, polimorfismo e composição: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/07-inheritance-polymorphism-and-composition/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [log_channel.py](log_channel.py).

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

### Saída

```text
log: Ready
fake answer ['Ready']
```

## Por que funciona

- `Notifier` é igual ao da aula. Ele só sabe que o canal tem `send()`, então um canal novo não exige mudança nele.
- **O contrato:** `send()` recebe um texto e devolve um texto. Um canal que devolvesse `None`, ou pedisse um segundo argumento obrigatório, quebraria o notificador mesmo com o nome certo.
- O falso guarda o que recebeu. O teste prova que o notificador entregou a mensagem e devolveu a resposta do canal, sem enviar nada.

## Respostas

1. **Herança é adequada** quando o novo tipo pode substituir o outro em todo lugar. `InvalidQuantity(ValueError)` é um exemplo: todo código que trata um `ValueError` pode tratá-lo.
2. **Composição é mais simples** quando um objeto só usa outro. O notificador não é um canal. Ele tem um, e você pode trocar o canal sem criar uma nova classe de notificador.
