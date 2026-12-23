# Engineering Automated Tests with `pytest`: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../external-libraries/04-pytest/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [study_records.py](study_records.py).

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

File: [test_study_records.py](test_study_records.py).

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

File: [pytest.ini](pytest.ini).

```ini
[pytest]
addopts = --strict-markers
markers =
    integration: tests that use the file system
```

## How to run it

- In the folder with the three files, `python -m pytest --collect-only` lists 12 tests: the two parametrized functions create five of them.
- `python -m pytest` runs the suite, and the 12 tests pass.
- `python -m pytest -m integration` runs only the test with the custom marker.

## Extension challenges

- **`conftest.py`:** move a fixture there only when a second test file needs it. Tests find it by name, without an import.
- **Deprecated form:** call `warnings.warn("use minutes", DeprecationWarning, stacklevel=2)` and check it with `with pytest.warns(DeprecationWarning, match="use minutes"):`.
- **Ratio:** `assert 20 / 60 == pytest.approx(0.3333, abs=0.0001)`. Write why this tolerance is enough for the person who reads the result.
- **HTTP:** start the local server in a fixture, `yield` its address, and stop the server after the `yield`. The [solution of the previous lesson](../03-requests/README.md) has a server that you can use.
- **CI:** a job that checks out the code, installs Python, runs `python -m pip install -r requirements.txt` and then `python -m pytest`. A clean machine finds dependencies that you forgot to declare.

## Why it works

- Each test has one reason to fail, and its name says which rule was broken.
- The tests of 0 and 1 stand on the two sides of the limit. A change from `<=` to `<` makes the test of 0 fail.
- `match` confirms the reason of the error. Without it, any other `ValueError` would also pass.
- `tmp_path` and `monkeypatch` clean up by themselves, so the tests can run in any order.
- `--strict-markers` turns a marker with a spelling mistake into an error.
