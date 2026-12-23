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
