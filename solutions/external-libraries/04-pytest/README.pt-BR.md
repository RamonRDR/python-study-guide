# Engenharia de Testes Automatizados com `pytest`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../external-libraries/04-pytest/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_records.py](study_records.py).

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

Arquivo: [test_study_records.py](test_study_records.py).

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

Arquivo: [pytest.ini](pytest.ini).

```ini
[pytest]
addopts = --strict-markers
markers =
    integration: tests that use the file system
```

## Como executar

- Na pasta com os três arquivos, `python -m pytest --collect-only` lista 12 testes: as duas funções parametrizadas criam cinco deles.
- `python -m pytest` executa a suíte, e os 12 testes passam.
- `python -m pytest -m integration` executa só o teste com o marcador próprio.

## Desafios de extensão

- **`conftest.py`:** mova uma fixture para lá só quando um segundo arquivo de teste precisar dela. Os testes a encontram pelo nome, sem importação.
- **Forma obsoleta:** chame `warnings.warn("use minutes", DeprecationWarning, stacklevel=2)` e confira com `with pytest.warns(DeprecationWarning, match="use minutes"):`.
- **Proporção:** `assert 20 / 60 == pytest.approx(0.3333, abs=0.0001)`. Escreva por que essa tolerância basta para quem lê o resultado.
- **HTTP:** inicie o servidor local em uma fixture, entregue o endereço com `yield` e pare o servidor depois do `yield`. A [solução da aula anterior](../03-requests/README.pt-BR.md) tem um servidor que você pode usar.
- **CI:** um job que baixa o código, instala o Python, executa `python -m pip install -r requirements.txt` e depois `python -m pytest`. Uma máquina limpa encontra dependências que você esqueceu de declarar.

## Por que funciona

- Cada teste tem um motivo para falhar, e o nome dele diz qual regra foi quebrada.
- Os testes de 0 e 1 ficam dos dois lados do limite. Uma troca de `<=` por `<` faz o teste de 0 falhar.
- `match` confirma o motivo do erro. Sem ele, qualquer outro `ValueError` também passaria.
- `tmp_path` e `monkeypatch` se desfazem sozinhos, então os testes podem ser executados em qualquer ordem.
- `--strict-markers` transforma em erro um marcador digitado errado.
