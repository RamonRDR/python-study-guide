# Ingeniería de Pruebas Automatizadas con `pytest`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../external-libraries/04-pytest/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_records.py](study_records.py).

```python
import json
import logging
import os
from pathlib import Path

logger = logging.getLogger(__name__)


def create_record(topic: str, minutes: int) -> dict[str, str | int]:
    clean_topic = topic.strip().lower()
    if not clean_topic:
        raise ValueError("topic must not be empty")
    if minutes <= 0:
        raise ValueError("minutes must be greater than zero")
    return {"topic": clean_topic, "minutes": minutes}


def save_record(record: dict[str, str | int], path: Path) -> None:
    path.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
    logger.info("record saved: %s", path.name)


def read_daily_goal() -> int:
    """Read STUDY_DAILY_GOAL, in minutes. The default is 60."""
    return int(os.environ.get("STUDY_DAILY_GOAL", "60"))


def show_record(record: dict[str, str | int]) -> None:
    print(f"{record['topic']}: {record['minutes']} minutes")
```

Archivo: [test_study_records.py](test_study_records.py).

```python
import json
import logging
from pathlib import Path

import pytest

from study_records import create_record, read_daily_goal, save_record, show_record


@pytest.fixture
def record() -> dict[str, str | int]:
    return {"topic": "pytest", "minutes": 30}


def test_valid_input_is_normalized(record: dict[str, str | int]) -> None:
    assert create_record("  PyTest ", 30) == record


def test_one_minute_is_accepted() -> None:
    assert create_record("pytest", 1)["minutes"] == 1


@pytest.mark.parametrize("topic", ["", "   "])
def test_empty_topic_is_rejected(topic: str) -> None:
    with pytest.raises(ValueError, match="topic must not be empty"):
        create_record(topic, 30)


@pytest.mark.parametrize("minutes", [0, -1, -60])
def test_invalid_duration_is_rejected(minutes: int) -> None:
    with pytest.raises(ValueError, match="greater than zero"):
        create_record("pytest", minutes)


@pytest.mark.integration
def test_record_is_saved_as_json(record: dict[str, str | int], tmp_path: Path) -> None:
    path = tmp_path / "record.json"
    save_record(record, path)
    assert json.loads(path.read_text(encoding="utf-8")) == record


def test_daily_goal_comes_from_the_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("STUDY_DAILY_GOAL", "45")
    assert read_daily_goal() == 45


def test_daily_goal_has_a_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("STUDY_DAILY_GOAL", raising=False)
    assert read_daily_goal() == 60


def test_record_is_shown(
    record: dict[str, str | int], capsys: pytest.CaptureFixture[str]
) -> None:
    show_record(record)
    assert capsys.readouterr().out == "pytest: 30 minutes\n"


def test_saving_is_logged(
    record: dict[str, str | int], tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    with caplog.at_level(logging.INFO, logger="study_records"):
        save_record(record, tmp_path / "record.json")
    assert caplog.messages == ["record saved: record.json"]
```

Archivo: [pytest.ini](pytest.ini).

```ini
[pytest]
addopts = --strict-markers
markers =
    integration: tests that use the file system
```

## Cómo ejecutarlo

- En la carpeta con los tres archivos, `python -m pytest --collect-only` lista 12 pruebas: las dos funciones parametrizadas crean cinco de ellas.
- `python -m pytest` ejecuta la suite, y las 12 pruebas pasan.
- `python -m pytest -m integration` ejecuta solo la prueba con el marcador propio.

## Retos de extensión

- **`conftest.py`:** mueve una fixture allí solo cuando un segundo archivo de pruebas la necesite. Las pruebas la encuentran por su nombre, sin importación.
- **Forma obsoleta:** llama a `warnings.warn("use minutes", DeprecationWarning, stacklevel=2)` y compruébalo con `with pytest.warns(DeprecationWarning, match="use minutes"):`.
- **Proporción:** `assert 20 / 60 == pytest.approx(0.3333, abs=0.0001)`. Escribe por qué esta tolerancia basta para quien lee el resultado.
- **HTTP:** inicia el servidor local en una fixture, entrega su dirección con `yield` y detén el servidor después del `yield`. La [solución de la lección anterior](../03-requests/README.es.md) tiene un servidor que puedes usar.
- **CI:** un job que descarga el código, instala Python, ejecuta `python -m pip install -r requirements.txt` y después `python -m pytest`. Una máquina limpia encuentra dependencias que olvidaste declarar.

## Por qué funciona

- Cada prueba tiene un motivo para fallar, y su nombre dice qué regla se rompió.
- Las pruebas de 0 y 1 están a los dos lados del límite. Un cambio de `<=` por `<` hace fallar la prueba de 0.
- `match` confirma el motivo del error. Sin él, cualquier otro `ValueError` también pasaría.
- `tmp_path` y `monkeypatch` se deshacen solos, así que las pruebas pueden ejecutarse en cualquier orden.
- `--strict-markers` convierte en error un marcador mal escrito.
