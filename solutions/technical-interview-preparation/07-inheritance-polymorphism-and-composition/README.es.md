# Herencia, polimorfismo y composición: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/07-inheritance-polymorphism-and-composition/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [log_channel.py](log_channel.py).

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

### Salida

```text
log: Ready
fake answer ['Ready']
```

## Por qué funciona

- `Notifier` es igual al de la lección. Solo sabe que el canal tiene `send()`, así que un canal nuevo no exige ningún cambio en él.
- **El contrato:** `send()` recibe un texto y devuelve un texto. Un canal que devolviera `None`, o pidiera un segundo argumento obligatorio, rompería el notificador aunque tuviera el nombre correcto.
- El falso guarda lo que recibió. La prueba demuestra que el notificador entregó el mensaje y devolvió la respuesta del canal, sin enviar nada.

## Respuestas

1. **La herencia es adecuada** cuando el tipo nuevo puede sustituir al otro en todas partes. `InvalidQuantity(ValueError)` es un ejemplo: todo código que trata un `ValueError` puede tratarlo.
2. **La composición es más simple** cuando un objeto solo usa otro. El notificador no es un canal. Tiene uno, y puedes cambiar el canal sin crear una nueva clase de notificador.
