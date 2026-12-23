# Engineering Lazy Iterator Pipelines with `itertools`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../standard-library/07-itertools/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [event_pipeline.py](event_pipeline.py).

```python
from itertools import chain, groupby, islice, pairwise


def classify(previous: int, current: int) -> str:
    if current > previous:
        return "up"
    if current < previous:
        return "down"
    return "same"


pages = [[10, 12, 15], [15, 15, 11], [9, 9], [14, 20]]
measurements = chain.from_iterable(pages)

# list() materializes only eight values here. The rest was not read yet.
preview = list(islice(measurements, 8))
print("Preview:", preview)

# The preview consumed its values, so put them back in front of the rest.
complete = chain(preview, measurements)

changes = (classify(previous, current) for previous, current in pairwise(complete))
for change, run in groupby(changes):
    print(f"{change}: {sum(1 for _ in run)}")
```

### Output

```text
Preview: [10, 12, 15, 15, 15, 11, 9, 9]
up: 2
same: 2
down: 2
same: 1
up: 2
```

## Why it works

- Ten measurements have nine differences, and the runs add up to nine: 2 + 2 + 2 + 1 + 2.
- `groupby()` groups only neighbors. For this reason `up` appears twice, which is what a summary of consecutive runs needs. Do not sort before it here.
- Bonus, consumption: `islice()` consumes eight values of `measurements`, and `chain`, `pairwise()`, the generator and `groupby()` ask for one value at a time only when the last `for` runs. Each `run` must be consumed before the next group.
- Bonus, materialization: only `list(islice(...))` stores values, and never more than eight. `sum(1 for _ in run)` counts without a list.
