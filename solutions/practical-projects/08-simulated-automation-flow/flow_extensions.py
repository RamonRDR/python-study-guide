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
