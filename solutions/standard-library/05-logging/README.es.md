# Diseñando Pipelines de Logging y Contratos de Contexto en Runtime: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../standard-library/05-logging/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [worker_logging.py](worker_logging.py).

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

### Salida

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

## El contrato

- **Responsable:** solo el punto de entrada llama a `configure_logging()`. Los módulos solo piden un logger por su nombre.
- **Destino lento:** pon un `QueueHandler` en el logger raíz y mueve el handler lento a un `QueueListener`, que escribe en otro hilo. El trabajo solo espera a la cola. Detén el listener al final, para que se escriban los últimos registros.
- **Varios procesos:** no deben escribir directamente en el mismo archivo, porque el bloqueo de un handler solo funciona dentro de un proceso. Envía los registros por una `multiprocessing.Queue` o un socket a un único proceso que escribe.
- **Nunca en el log:** contraseñas y tokens de acceso, la cabecera `Authorization`, datos personales como el correo o números de documento, y el contenido completo de una página o solicitud.

## Por qué funciona

- `worker.fetch` crea el registro `DEBUG`, pero la consola solo acepta `INFO` o superior. El logger decide qué se crea, y cada handler decide qué escribe. Para ver el registro, baja el nivel de la consola.
- Solo el logger raíz tiene handlers. Los registros de `worker` llegan a él por propagación, una vez. Añadir la consola también a `worker` imprimiría cada línea dos veces.
- El adaptador añade `job_id` a los registros del trabajo, y el valor por defecto `-` protege los registros de otros paquetes.
- La función auxiliar escribe `fetch_page` y no `log_step`, gracias a `stacklevel=2`.
- El error se registra una vez, donde se trata. Cada destino recibe un traceback, que el programa solo cuenta porque su texto contiene la ruta de tu equipo.
