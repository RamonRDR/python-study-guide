# Comentários versus Logging em Python: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../comments-and-documentation/05-comments-vs-logging/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [import_customers.py](import_customers.py).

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

### Saída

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

## Decisões sobre cada linha

- `# The job started at runtime.` é um fato de uma execução, útil para quem opera o programa. Vira `logger.info`, com o arquivo e o número de linhas.
- `# TODO: print every processed customer.` deve ser removido. Imprimir cada cliente expõe dados pessoais e enche a saída. Quando o detalhe é útil, `logger.debug` registra só o número da linha.
- `print(f"Could not import {file_name}")` esconde uma falha. A função lança uma exceção, porque não consegue fazer o seu trabalho, e o programa que a chama decide o que mostrar ao usuário.
- `logger.info("The tax rate is fixed by regulation.")` é um motivo estável, não um evento. Vira um comentário ao lado da constante.
- `logger.error("Customer password=%s", password)` deve ser removido imediatamente: uma senha nunca vai para um log. Se já foi executado, troque a senha e limpe os logs guardados.

## Por que funciona

- Com o nível `DEBUG`, todos os registros aparecem. Com `WARNING`, aparece só a linha ignorada. O resultado da função é o mesmo: o nível muda o que é registrado, não o que o programa faz.
- Um ID ausente é um `WARNING` porque a importação se recupera e continua. Um arquivo vazio é uma exceção porque não há o que continuar.
