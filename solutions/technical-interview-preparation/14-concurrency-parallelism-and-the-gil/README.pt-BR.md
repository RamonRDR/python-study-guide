# Concorrência, paralelismo e GIL: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/14-concurrency-parallelism-and-the-gil/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [counter_checks.py](counter_checks.py).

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

### Saída

```text
4 x 250: 1000
4 x 0: 0
(0, 1) rejected: workers must be a positive integer
(1, -1) rejected: updates must be a nonnegative integer
(2.0, 1) rejected: workers must be a positive integer
(1, True) rejected: updates must be a nonnegative integer
```

## Por que funciona

- `future.result()` espera cada trabalhador e lança a exceção dele, se houver. Sem ele, uma falha em uma thread poderia passar despercebida.

## Respostas

1. `count += 1` lê, soma e grava. Sem uma trava, duas threads podem ler o mesmo valor, e uma atualização se perde. Isso depende de quando o sistema troca de uma thread para a outra, então cem execuções corretas só dizem que o momento ruim ainda não ocorreu.
2. A trava deixa só uma thread atualizar por vez, então aqui não há ganho de velocidade, e há o custo da trava. O exemplo mostra um total correto. Para falar de velocidade, meça uma tarefa real e compare com uma versão sem threads.
