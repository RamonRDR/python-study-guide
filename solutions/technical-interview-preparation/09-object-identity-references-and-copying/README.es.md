# Identidad de objetos, referencias y copias: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/09-object-identity-references-and-copying/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [shared_steps.py](shared_steps.py).

```python
from copy import copy, deepcopy

steps = ["draft"]
original = {"today": steps, "tomorrow": steps}
shallow = copy(original)
deep = deepcopy(original)

print("Shallow, new dictionary:", shallow is not original)
print("Shallow, same list:", shallow["today"] is original["today"])
print("Deep, same list:", deep["today"] is original["today"])
print("Deep, one list in the two keys:", deep["today"] is deep["tomorrow"])

deep["today"].append("review")
print("Original after a change in deep:", original)
print("Deep:", deep)

shallow["today"].append("publish")
print("Original after a change in shallow:", original)
```

### Salida

```text
Shallow, new dictionary: True
Shallow, same list: True
Deep, same list: False
Deep, one list in the two keys: True
Original after a change in deep: {'today': ['draft'], 'tomorrow': ['draft']}
Deep: {'today': ['draft', 'review'], 'tomorrow': ['draft', 'review']}
Original after a change in shallow: {'today': ['draft', 'publish'], 'tomorrow': ['draft', 'publish']}
```

## Por qué funciona

- La copia superficial crea solo el diccionario externo. Sus claves llevan a la misma lista, así que un cambio aparece en el original.
- La copia profunda recuerda qué objetos ya copió. Las dos claves compartían una lista en el original, y comparten una lista nueva en la copia: `review` aparece en las dos.
- Elige según quién posee los datos. Ninguna copia cuando compartir es intencional, una superficial cuando solo añades o quitas claves, y una profunda cuando vas a cambiar las listas de dentro.
