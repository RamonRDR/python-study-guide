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
