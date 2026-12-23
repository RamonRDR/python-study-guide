# Contêineres Especializados e Contratos de Coleções: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../standard-library/06-collections/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [task_simulation.py](task_simulation.py).

```python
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
```

### Saída

```text
Total received: 7
- email: 4
- report: 2
- backup: 1
Processed: T1, T2, T3, T4, T5, T6, T7
History: T3, T4, T5, T6, T7
Retry limit: 5
Retry limit after a runtime change: 1
```

## Por que funciona

- `list.pop(0)` dá a mesma ordem, mas move todos os itens que restam. `deque.popleft()` não move.
- A ordem completa é uma lista comum, porque só cresce e é lida uma vez. Um contêiner especial não traz vantagem ali.
- A última linha mostra que `ChainMap` consulta os dicionários originais a cada leitura: uma mudança em `runtime` aparece na hora.
