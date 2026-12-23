# Controlling JSON Serialization and Decoding Contracts: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../standard-library/03-json/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [settings_contract.py](settings_contract.py).

```python
import json

FIELDS = {"theme", "refresh_seconds", "enabled"}


def reject_constant(name: str) -> None:
    raise ValueError(f"constant not allowed: {name}")


def build_unique(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for name, value in pairs:
        if name in result:
            raise ValueError(f"duplicate field: {name}")
        result[name] = value
    return result


def decode_settings(text: str) -> dict[str, object]:
    data = json.loads(text, parse_constant=reject_constant, object_pairs_hook=build_unique)
    if not isinstance(data, dict):
        raise ValueError("the settings must be an object")
    if set(data) != FIELDS:
        raise ValueError(f"fields must be exactly {sorted(FIELDS)}")

    theme, seconds = data["theme"], data["refresh_seconds"]
    if not isinstance(theme, str) or not theme.strip():
        raise ValueError("theme must be a non-empty string")
    if isinstance(seconds, bool) or not isinstance(seconds, int) or not 1 <= seconds <= 3600:
        raise ValueError("refresh_seconds must be an integer from 1 to 3600")
    if not isinstance(data["enabled"], bool):
        raise ValueError("enabled must be a boolean")
    return data


def encode_settings(data: dict[str, object]) -> str:
    return json.dumps(
        data, allow_nan=False, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    )


cases = {
    "valid settings": '{"theme": "sepia", "refresh_seconds": 30, "enabled": true}',
    "missing field": '{"theme": "sepia", "enabled": true}',
    "duplicate field": '{"theme": "a", "theme": "b", "refresh_seconds": 30, "enabled": true}',
    "NaN value": '{"theme": "sepia", "refresh_seconds": NaN, "enabled": true}',
    "wrong top-level type": '["theme"]',
    "refresh_seconds = true": '{"theme": "sepia", "refresh_seconds": true, "enabled": true}',
    "refresh_seconds = 0": '{"theme": "sepia", "refresh_seconds": 0, "enabled": true}',
}

for name, text in cases.items():
    try:
        print(f"{name}: {encode_settings(decode_settings(text))}")
    except ValueError as error:
        print(f"{name}: rejected, {error}")
```

### Output

```text
valid settings: {"enabled":true,"refresh_seconds":30,"theme":"sepia"}
missing field: rejected, fields must be exactly ['enabled', 'refresh_seconds', 'theme']
duplicate field: rejected, duplicate field: theme
NaN value: rejected, constant not allowed: NaN
wrong top-level type: rejected, the settings must be an object
refresh_seconds = true: rejected, refresh_seconds must be an integer from 1 to 3600
refresh_seconds = 0: rejected, refresh_seconds must be an integer from 1 to 3600
```

## Why it works

- By default, `json.loads()` accepts `NaN` and keeps only the last duplicate field. The two hooks turn both cases into errors, because a setting must not disappear in silence.
- The boolean test comes first because `isinstance(True, int)` is true and `1 <= True` is also true.
- Comparing the set of names rejects both missing and unknown fields. An unknown field is often a spelling mistake.
- Broken JSON raises `JSONDecodeError`. It is a `ValueError`, so the same `except` catches it.
- Sorted keys and compact separators give the same text for the same data, which helps to compare files.
