# Comentarios frente a Logging en Python: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../comments-and-documentation/05-comments-vs-logging/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [import_customers.py](import_customers.py).

```python
import logging
import sys

logger = logging.getLogger(__name__)

# The fictional rate comes from a yearly regulation, so it changes only
# with a new program version.
TAX_RATE = 0.2


def import_customers(file_name: str, rows: list[dict[str, str]]) -> int:
    """Return how many fictional customers were imported."""
    if not rows:
        raise ValueError(f"no rows in {file_name}")

    logger.info("Import started: file=%s rows=%d", file_name, len(rows))
    imported = 0
    for row_number, row in enumerate(rows, start=1):
        if not row.get("customer_id"):
            logger.warning("Row skipped: file=%s row=%d reason=missing_id", file_name, row_number)
            continue
        imported += 1
        logger.debug("Row imported: file=%s row=%d", file_name, row_number)
    return imported


def run(level: int) -> None:
    """Import the same rows with one logging level."""
    logging.getLogger().setLevel(level)
    print("Level:", logging.getLevelName(level))
    rows = [{"customer_id": "C-1"}, {"customer_id": ""}]
    print("Imported customers:", import_customers("customers.csv", rows))


if __name__ == "__main__":
    logging.basicConfig(stream=sys.stdout, format="%(levelname)s %(message)s")
    run(logging.DEBUG)
    run(logging.WARNING)
    try:
        import_customers("empty.csv", [])
    except ValueError as error:
        print("The import could not run:", error)
```

### Salida

```text
Level: DEBUG
INFO Import started: file=customers.csv rows=2
DEBUG Row imported: file=customers.csv row=1
WARNING Row skipped: file=customers.csv row=2 reason=missing_id
Imported customers: 1
Level: WARNING
WARNING Row skipped: file=customers.csv row=2 reason=missing_id
Imported customers: 1
The import could not run: no rows in empty.csv
```

## Decisiones sobre cada línea

- `# The job started at runtime.` es un hecho de una ejecución, útil para quien opera el programa. Se convierte en `logger.info`, con el archivo y el número de filas.
- `# TODO: print every processed customer.` debe eliminarse. Imprimir cada cliente expone datos personales y llena la salida. Cuando el detalle es útil, `logger.debug` registra solo el número de fila.
- `print(f"Could not import {file_name}")` oculta un fallo. La función lanza una excepción, porque no puede hacer su trabajo, y el programa que la llama decide qué mostrar al usuario.
- `logger.info("The tax rate is fixed by regulation.")` es un motivo estable, no un evento. Se convierte en un comentario junto a la constante.
- `logger.error("Customer password=%s", password)` debe eliminarse de inmediato: una contraseña nunca va a un log. Si ya se ejecutó, cambia la contraseña y limpia los logs guardados.

## Por qué funciona

- Con el nivel `DEBUG` aparecen todos los registros. Con `WARNING` aparece solo la fila omitida. El resultado de la función es el mismo: el nivel cambia lo que se registra, no lo que hace el programa.
- Un ID ausente es un `WARNING` porque la importación se recupera y continúa. Un archivo vacío es una excepción porque no hay nada que continuar.
