# Fluxo Simulado de Automação: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../practical-projects/08-simulated-automation-flow/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

O código abaixo usa o módulo do projeto sem mudá-lo, então execute-o a partir de uma cópia deste repositório. No seu projeto, você pode acrescentar as mesmas funções ao módulo e escrever as conferências como testes.

## Solução

Arquivo: [flow_exercise.py](flow_exercise.py).

```python
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "08-simulated-automation-flow"
sys.path.insert(0, str(PROJECT))

from automation_flow import AutomationRequest, SimulationPolicy, StepName, run_automation

request = AutomationRequest("DEMO-001", ("north", "south", "west", "east"))

result = run_automation(request)
evidence = {item.key: item.value for item in result.evidence}
print("input_count:", evidence["input_count"])
print("processed_count:", evidence["processed_count"])
print("Output:", result.output_items)
print("Events:", len(result.events))

failed = run_automation(request, policy=SimulationPolicy(fail_at=StepName.PROCESS))
for step in failed.steps:
    print(step.step, step.status)
print("Evidence that remains:", [item.key for item in failed.evidence])
print("Output:", failed.output_items, "| events:", len(failed.events))
```

### Saída · flow_exercise.py

```text
input_count: 4
processed_count: 4
Output: ('NORTH', 'SOUTH', 'WEST', 'EAST')
Events: 8
prepare succeeded
process failed
verify skipped
finalize skipped
Evidence that remains: ['request_id', 'input_count']
Output: () | events: 6
```

Arquivo: [flow_extensions.py](flow_extensions.py).

```python
from collections.abc import Callable, Iterator
from dataclasses import asdict, dataclass
from graphlib import TopologicalSorter
import json

Items = tuple[str, ...]


class TemporaryFailure(Exception):
    """Report a failure that may work on another attempt."""


@dataclass(frozen=True)
class Step:
    """One pure operation, the steps that it needs and its attempts."""

    name: str
    action: Callable[[Items], Items]
    needs: tuple[str, ...] = ()
    attempts: int = 1


@dataclass(frozen=True)
class StepOutcome:
    name: str
    status: str
    attempts: int
    duration: int


@dataclass(frozen=True)
class FlowResult:
    steps: tuple[StepOutcome, ...]
    events: tuple[str, ...]
    output: Items

    def __post_init__(self) -> None:
        failed = any(step.status != "succeeded" for step in self.steps)
        if failed and self.output:
            raise ValueError("a failed flow must not publish an output")


def execution_order(steps: list[Step]) -> list[Step]:
    """Respect the dependencies. Between free steps, keep the order of the list."""
    by_name = {step.name: step for step in steps}
    if len(by_name) != len(steps):
        raise ValueError("step names must be unique")
    if any(name not in by_name for step in steps for name in step.needs):
        raise ValueError("a step needs an unknown step")
    sorter = TopologicalSorter({step.name: step.needs for step in steps})
    sorter.prepare()
    order: list[Step] = []
    while sorter.is_active():
        ready = sorted(sorter.get_ready(), key=lambda name: steps.index(by_name[name]))
        order += [by_name[name] for name in ready]
        sorter.done(*ready)
    return order


def run_flow(items: Items, steps: list[Step], clock: Callable[[], int]) -> FlowResult:
    outcomes: dict[str, StepOutcome] = {}
    events: list[str] = []
    for step in execution_order(steps):
        if any(outcomes[name].status != "succeeded" for name in step.needs):
            outcomes[step.name] = StepOutcome(step.name, "skipped", 0, 0)
            events.append(f"{step.name}: skipped")
            continue
        start, status, attempt = clock(), "failed", 0
        while status == "failed" and attempt < step.attempts:
            attempt += 1
            try:
                items = step.action(items)
            except TemporaryFailure:
                events.append(f"{step.name}: attempt {attempt} failed")
            else:
                status = "succeeded"
                events.append(f"{step.name}: attempt {attempt} succeeded")
        outcomes[step.name] = StepOutcome(step.name, status, attempt, clock() - start)
    complete = all(outcome.status == "succeeded" for outcome in outcomes.values())
    return FlowResult(tuple(outcomes.values()), tuple(events), items if complete else ())


def render_markdown(result: FlowResult) -> str:
    lines = ["| Step | Status | Attempts | Duration |", "| --- | --- | ---: | ---: |"]
    lines += [f"| {s.name} | {s.status} | {s.attempts} | {s.duration} |" for s in result.steps]
    return "\n".join(lines) + "\n"


def transform_with(function: Callable[[str], str]) -> Callable[[Items], Items]:
    return lambda items: tuple(function(item) for item in items)


def fail_times(times: int, action: Callable[[Items], Items]) -> Callable[[Items], Items]:
    remaining = times

    def run(items: Items) -> Items:
        nonlocal remaining
        if remaining > 0:
            remaining -= 1
            raise TemporaryFailure
        return action(items)

    return run


def fake_clock(step: int = 5) -> Callable[[], int]:
    values: Iterator[int] = iter(range(0, 10_000, step))
    return lambda: next(values)


def require_unique(items: Items) -> Items:
    if len(set(items)) != len(items):
        raise TemporaryFailure
    return items


def build_steps(failures: int) -> list[Step]:
    return [
        Step("publish", tuple, needs=("verify", "archive")),
        Step("prepare", transform_with(str.strip)),
        Step("process", fail_times(failures, transform_with(str.title)), ("prepare",), attempts=3),
        Step("verify", require_unique, needs=("process",)),
        Step("archive", tuple, needs=("process",)),
    ]


result = run_flow((" north ", "south"), build_steps(failures=1), fake_clock())
print("Output:", result.output)
print("\n".join(result.events))
print(render_markdown(result), end="")
restored = json.loads(json.dumps(asdict(result)))
print("JSON:", restored["steps"][1])

failed = run_flow((" north ", "south"), build_steps(failures=3), fake_clock())
print("Failed flow:", [(step.name, step.status) for step in failed.steps], failed.output)

try:
    execution_order([Step("a", tuple, needs=("b",)), Step("b", tuple, needs=("a",))])
except ValueError as error:
    print("Rejected:", error.args[0])
```

### Saída · flow_extensions.py

```text
Output: ('North', 'South')
prepare: attempt 1 succeeded
process: attempt 1 failed
process: attempt 2 succeeded
verify: attempt 1 succeeded
archive: attempt 1 succeeded
publish: attempt 1 succeeded
| Step | Status | Attempts | Duration |
| --- | --- | ---: | ---: |
| prepare | succeeded | 1 | 5 |
| process | succeeded | 2 | 5 |
| verify | succeeded | 1 | 5 |
| archive | succeeded | 1 | 5 |
| publish | succeeded | 1 | 5 |
JSON: {'name': 'process', 'status': 'succeeded', 'attempts': 2, 'duration': 5}
Failed flow: [('prepare', 'succeeded'), ('process', 'failed'), ('verify', 'skipped'), ('archive', 'skipped'), ('publish', 'skipped')] ()
Rejected: nodes are in a cycle
```

## Exercício: as previsões

- **Sucesso:** quatro itens entram e quatro são processados, e a saída fica em maiúsculas e na mesma ordem. Cada uma das quatro etapas cria dois eventos, então são oito.
- **Falha em `PROCESS`:** `VERIFY` e `FINALIZE` são puladas. Só a evidência de `PREPARE` permanece, e nada é publicado. São seis eventos: dois para cada etapa iniciada e um para cada etapa pulada.

## Desafios de extensão

- O segundo arquivo é um pequeno fluxo escrito de novo, porque a ordem fixa do projeto é uma das regras dele. Ele cobre os sete desafios e tem menos verificações que o projeto.
- **1. Quinta etapa:** `archive` é mais um item da lista. No projeto, uma nova etapa exige mudanças em `StepName`, `STEP_ORDER`, na evidência e nos testes da quantidade de eventos.
- **2. Função configurável:** `transform_with()` recebe qualquer função de texto para texto, como `str.title`.
- **3. Repetição:** só `TemporaryFailure` é repetida, com um limite. Cada tentativa é um evento, sempre na mesma ordem. Outra exceção para o programa, porque é um defeito.
- **4. Durações:** o relógio é um parâmetro. O falso avança 5 a cada leitura, então a saída nunca muda. Em uso real, passe uma função que lê `time.monotonic_ns()`.
- **5 e 6. JSON e renderizador:** os dois recebem o resultado pronto. `run_flow()` não sabe que eles existem.
- **7. Dependências:** `publish` é a primeira da lista e é executada por último, porque precisa de duas etapas. Quando `process` falha, tudo que depende dela é pulado. Um ciclo é rejeitado antes de qualquer etapa.
