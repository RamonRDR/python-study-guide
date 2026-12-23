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
