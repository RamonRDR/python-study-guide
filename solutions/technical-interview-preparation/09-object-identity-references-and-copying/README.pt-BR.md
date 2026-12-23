# Identidade de objetos, referências e cópias: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/09-object-identity-references-and-copying/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [shared_steps.py](shared_steps.py).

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

### Saída

```text
Shallow, new dictionary: True
Shallow, same list: True
Deep, same list: False
Deep, one list in the two keys: True
Original after a change in deep: {'today': ['draft'], 'tomorrow': ['draft']}
Deep: {'today': ['draft', 'review'], 'tomorrow': ['draft', 'review']}
Original after a change in shallow: {'today': ['draft', 'publish'], 'tomorrow': ['draft', 'publish']}
```

## Por que funciona

- A cópia rasa cria só o dicionário externo. As chaves dela levam à mesma lista, então uma mudança aparece no original.
- A cópia profunda lembra quais objetos já copiou. As duas chaves dividiam uma lista no original, e dividem uma lista nova na cópia: `review` aparece nas duas.
- Escolha pela posse dos dados. Nenhuma cópia quando dividir é intencional, uma rasa quando você só acrescenta ou remove chaves, e uma profunda quando for mudar as listas de dentro.
