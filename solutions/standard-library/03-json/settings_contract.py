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
