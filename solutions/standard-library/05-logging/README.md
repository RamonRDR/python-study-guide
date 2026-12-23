# Engineering Logging Pipelines and Runtime Context Contracts: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../standard-library/05-logging/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [worker_logging.py](worker_logging.py).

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

### Output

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

## The contract

- **Owner:** only the entry point calls `configure_logging()`. The modules just ask for a logger by name.
- **Slow destination:** put one `QueueHandler` on the root logger and move the slow handler to a `QueueListener`, which writes in another thread. The work of the job only waits for the queue. Stop the listener at the end, so that the last records are written.
- **Several processes:** they must not write to the same file directly, because the lock of a handler works only inside one process. Send the records through a `multiprocessing.Queue` or a socket to a single process that writes.
- **Never in the log:** passwords and access tokens, the `Authorization` header, personal data such as email or document numbers, and the full content of a page or request.

## Why it works

- `worker.fetch` creates the `DEBUG` record, but the console accepts only `INFO` and above. The logger decides what is created, and each handler decides what it writes. To see the record, lower the level of the console.
- Handlers exist only on the root logger. The records of `worker` arrive there by propagation, once. Adding the console again to `worker` would print every line twice.
- The adapter adds `job_id` to the records of the job, and the default `-` protects the records of other packages.
- The helper writes `fetch_page` and not `log_step`, because of `stacklevel=2`.
- The error is logged once, where it is handled. Each destination receives one traceback, which the program counts because its text contains the path of your computer.
