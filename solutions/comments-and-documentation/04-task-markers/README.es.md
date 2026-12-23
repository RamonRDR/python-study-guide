# Marcadores de Tareas y Seguimiento Técnico: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../comments-and-documentation/04-task-markers/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [rewritten_markers.py](rewritten_markers.py).

```python
def parse_code(raw_code: str) -> str:
    """Return a fictional product code without surrounding spaces."""
    # TODO(#128): Accept codes separated by semicolons after the import format
    # is approved. Remove this marker when the format test covers semicolons.

    # FIXME(#241): Codes such as "0042" lose their leading zeroes in the export.
    # Remove this marker when the export keeps the code as text.
    return raw_code.strip()


# NOTE: Rates are fractions: 0.15 means 15 percent.
SERVICE_RATE = 0.15


def calculate_service_fee(amount: float) -> float:
    """Return the fictional service fee for an amount."""
    # HACK(#305): The fictional provider sends negative amounts for refunds.
    # Remove abs() when the provider sends a separate refund field.
    return abs(amount) * SERVICE_RATE


print(parse_code(" 0042 "))
print(calculate_service_fee(-200.0))
```

### Salida

```text
0042
30.0
```

## Decisiones sobre cada marcador

- `TODO: improve parser`: la etiqueta es correcta, pero "improve" no es una acción. El texto nuevo dice qué aceptar, cuándo, y qué prueba permite quitarlo. Necesita una issue.
- `TODO(Ramon): fix leading zeroes later`: perder ceros es un defecto que ya existe, así que la etiqueta es `FIXME`. Una issue sustituye el nombre de una persona, y "later" se convierte en una condición.
- `TODO: rates are fractions`: no hay trabajo que hacer. Es un hecho que ayuda a quien lee, así que se convierte en `NOTE`, sin issue ni condición para quitarlo.
- `HACK: temporary workaround`: la etiqueta puede ser correcta, pero faltaban el motivo, la issue y el fin de "temporary".
- `XXX: check tenant isolation`: un cliente podría ver los datos de otro. Esto no debe quedarse como comentario: abre una issue prioritaria, escribe una prueba y bloquea la publicación hasta que pase. Por eso no aparece en el código anterior.

## Buscar en un proyecto

- `git grep -nE "TODO|FIXME|HACK|XXX|NOTE"` lista los marcadores con archivo y línea. La respuesta depende de tu proyecto; una buena revisión da una clase y un motivo a cada marcador.
- Activo: la issue está abierta y la condición no ha ocurrido. Obsoleto: ya nadie sabe el motivo, o la issue no existe. Resuelto: la condición ocurrió, así que borra el marcador. Innecesario: repite el código o describe un deseo.
