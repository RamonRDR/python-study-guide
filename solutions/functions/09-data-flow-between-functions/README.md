# Data Flow Between Functions: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../functions/09-data-flow-between-functions/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [temperature_pipeline.py](temperature_pipeline.py).

```python
MIN_TEMPERATURE = -50
MAX_TEMPERATURE = 50


def clamp_temperature(temperature: int) -> int:
    return max(MIN_TEMPERATURE, min(temperature, MAX_TEMPERATURE))


def classify_temperature(temperature: int) -> str:
    if temperature >= 30:
        return "hot"
    if temperature < 10:
        return "cold"
    return "mild"


def build_temperature_report(city: str, temperature: int) -> str:
    clamped_temperature = clamp_temperature(temperature)
    category = classify_temperature(clamped_temperature)
    return f"{city}: {clamped_temperature} degrees ({category})"


print(build_temperature_report("Aurora", 75))
print(build_temperature_report("Lagoon", 22))
print(build_temperature_report("Frosthaven", -80))
```

### Output

```text
Aurora: 50 degrees (hot)
Lagoon: 22 degrees (mild)
Frosthaven: -50 degrees (cold)
```

## Data flow

For Aurora: `75` → `clamp_temperature()` → `50` → `classify_temperature()` → `"hot"` → the final text. The city goes directly to the final text.

## Why it works

- `min()` applies the upper limit and `max()` the lower one. Two `if` statements are also correct.
- The report uses the clamped value in both places. Using the original in the text would show 75 with a category calculated from 50.
- The clamp hides a possible sensor error. In a real system, also record that the value was changed.
