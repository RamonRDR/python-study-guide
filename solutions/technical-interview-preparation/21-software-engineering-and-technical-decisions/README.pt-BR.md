# Engenharia de software e decisões técnicas: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/21-software-engineering-and-technical-decisions/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [report_checks.py](report_checks.py).

```python
from collections.abc import Callable, Iterable


def progress_report(learner: str, load_completed: Callable[[str], Iterable[int]]) -> dict[str, int]:
    if not isinstance(learner, str) or not learner.strip():
        raise ValueError("learner must be nonblank text")
    completed = set()
    for lesson_id in load_completed(learner):
        if type(lesson_id) is not int or lesson_id < 1:
            raise ValueError("invalid lesson identifier")
        completed.add(lesson_id)
    return {"completed": len(completed)}


def unavailable_storage(learner: str) -> list[int]:
    raise ConnectionError("storage is unavailable")


print("Repeated lessons:", progress_report("learner-a", lambda learner: [1, 2, 2]))
print("No lessons:", progress_report("learner-a", lambda learner: []))
for name, learner, loader in (
    ("invalid ID", "learner-a", lambda learner: [0]),
    ("blank learner", " ", lambda learner: [1]),
    ("storage failure", "learner-a", unavailable_storage),
):
    try:
        progress_report(learner, loader)
    except (ValueError, ConnectionError) as error:
        print(f"{name}: {type(error).__name__}, {error}")
```

### Saída

```text
Repeated lessons: {'completed': 2}
No lessons: {'completed': 0}
invalid ID: ValueError, invalid lesson identifier
blank learner: ValueError, learner must be nonblank text
storage failure: ConnectionError, storage is unavailable
```

## Casos de aceitação

- As aulas 1, 2 e 2 dão 2 aulas concluídas, e um histórico vazio dá 0.
- Um ID menor que 1 ou um estudante em branco gera `ValueError`.
- Uma falha do armazenamento chega a quem chamou. O relatório nunca mostra 0 no lugar dela.

## Um ADR curto

- **Contexto:** a regra precisa ser testada sem banco, e o armazenamento pode mudar.
- **Decisão:** a função recebe o carregador como argumento.
- **Alternativa:** consultar o banco dentro da regra. Tem menos peças, mas cada teste precisa de um banco, e uma falha da consulta se mistura com uma falha da regra.
- **Consequência:** quem chama precisa ligar as partes, e a consulta real precisa de um teste de integração próprio.

## Medição e retorno

- **Troca e medição:** contar em Python carrega todos os IDs, e `COUNT(DISTINCT ...)` carregaria um número. Meça o tempo e as linhas do histórico real antes de mudar.
- **Retorno:** o relatório só lê, então voltar à versão anterior basta. Se a mudança incluísse uma migração, mantenha a coluna antiga até confirmar a nova versão.
