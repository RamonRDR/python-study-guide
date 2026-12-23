# Projetando Pipelines de Logging e Contratos de Contexto em Runtime: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../standard-library/05-logging/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [worker_logging.py](worker_logging.py).

```python
import io
import logging
import logging.config
from typing import TextIO

LINE = "%(levelname)s %(name)s %(funcName)s job=%(job_id)s %(message)s"


def configure_logging(console: TextIO, alerts: TextIO) -> None:
    """Configure every logger. Only the entry point of the application calls this."""
    logging.config.dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {"line": {"format": LINE, "defaults": {"job_id": "-"}}},
            "handlers": {
                "console": {
                    "class": "logging.StreamHandler",
                    "level": "INFO",
                    "formatter": "line",
                    "stream": console,
                },
                "alerts": {
                    "class": "logging.StreamHandler",
                    "level": "ERROR",
                    "formatter": "line",
                    "stream": alerts,
                },
            },
            "root": {"level": "WARNING", "handlers": ["console", "alerts"]},
            "loggers": {
                "worker": {"level": "INFO"},
                "worker.fetch": {"level": "DEBUG"},
                "worker.parse": {},
            },
        }
    )


def for_job(name: str, job_id: str) -> logging.LoggerAdapter:
    return logging.LoggerAdapter(logging.getLogger(name), {"job_id": job_id})


def log_step(log: logging.LoggerAdapter, step: str) -> None:
    # stacklevel=2 reports the function that called this helper.
    log.info("step finished: %s", step, stacklevel=2)


def fetch_page(job_id: str) -> None:
    log = for_job("worker.fetch", job_id)
    log.debug("request prepared")
    log_step(log, "fetch")


def parse_page(job_id: str, text: str) -> None:
    log = for_job("worker.parse", job_id)
    log.info("parsing %d characters", len(text))
    try:
        int(text)
    except ValueError:
        log.exception("the page is not a number")


def show(title: str, text: str) -> None:
    print(title)
    for line in text.splitlines():
        if " job=" in line:
            print(" ", line)
    print("  tracebacks:", text.count("Traceback"))


def main() -> None:
    console, alerts = io.StringIO(), io.StringIO()
    configure_logging(console, alerts)

    fetch_page("job-7")
    parse_page("job-7", "not a number")
    logging.getLogger("other_package").warning("a record without job_id")

    show("Console", console.getvalue())
    show("Alerts", alerts.getvalue())
    for name in ("worker.fetch", "worker.parse", "other_package"):
        print(name, "creates DEBUG:", logging.getLogger(name).isEnabledFor(logging.DEBUG))


if __name__ == "__main__":
    main()
```

### Saída

```text
Console
  INFO worker.fetch fetch_page job=job-7 step finished: fetch
  INFO worker.parse parse_page job=job-7 parsing 12 characters
  ERROR worker.parse parse_page job=job-7 the page is not a number
  WARNING other_package main job=- a record without job_id
  tracebacks: 1
Alerts
  ERROR worker.parse parse_page job=job-7 the page is not a number
  tracebacks: 1
worker.fetch creates DEBUG: True
worker.parse creates DEBUG: False
other_package creates DEBUG: False
```

## O contrato

- **Responsável:** só o ponto de entrada chama `configure_logging()`. Os módulos apenas pedem um logger pelo nome.
- **Destino lento:** ponha um `QueueHandler` no logger raiz e mova o handler lento para um `QueueListener`, que grava em outra thread. O trabalho só espera pela fila. Pare o listener no fim, para que os últimos registros sejam gravados.
- **Vários processos:** eles não devem gravar diretamente no mesmo arquivo, porque a trava de um handler só funciona dentro de um processo. Envie os registros por uma `multiprocessing.Queue` ou um socket para um único processo que grava.
- **Nunca no log:** senhas e tokens de acesso, o cabeçalho `Authorization`, dados pessoais como e-mail ou números de documento, e o conteúdo completo de uma página ou requisição.

## Por que funciona

- `worker.fetch` cria o registro `DEBUG`, mas o console só aceita `INFO` ou acima. O logger decide o que é criado, e cada handler decide o que grava. Para ver o registro, baixe o nível do console.
- Só o logger raiz tem handlers. Os registros de `worker` chegam a ele por propagação, uma vez. Acrescentar o console também em `worker` imprimiria cada linha duas vezes.
- O adaptador acrescenta `job_id` aos registros do trabalho, e o padrão `-` protege os registros de outros pacotes.
- A função auxiliar grava `fetch_page` e não `log_step`, por causa de `stacklevel=2`.
- O erro é registrado uma vez, onde é tratado. Cada destino recebe um traceback, que o programa só conta porque o texto dele contém o caminho do seu computador.
