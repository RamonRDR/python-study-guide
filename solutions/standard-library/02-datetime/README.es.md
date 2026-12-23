# Trabajar con Fechas y Cálculos de Tiempo Usando `datetime`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../standard-library/02-datetime/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [schedule_shift.py](schedule_shift.py).

```python
from datetime import UTC, datetime, timedelta, timezone

SOURCE_ZONE = timezone(timedelta(hours=-3))

parsed = datetime.strptime("2026-10-15 09:30", "%Y-%m-%d %H:%M")
start = parsed.replace(tzinfo=SOURCE_ZONE)
duration = timedelta(days=2, hours=4)

local_end = start + duration
utc_end = local_end.astimezone(UTC)

print("Local:", local_end.isoformat())
print("UTC:", utc_end.isoformat())
print("Duration in seconds:", duration.total_seconds())
print("Formatted UTC:", utc_end.strftime("%Y-%m-%d %H:%M"))
print("Same instant:", local_end == utc_end)
```

### Salida

```text
Local: 2026-10-17T13:30:00-03:00
UTC: 2026-10-17T16:30:00+00:00
Duration in seconds: 187200.0
Formatted UTC: 2026-10-17 16:30
Same instant: True
```

## Por qué funciona

- `09:30` más 4 horas son `13:30`, dos días después. En UTC, el reloj marca tres horas más: `16:30`.
- La última línea es `True`: los dos objetos muestran relojes diferentes para el mismo instante.

## Respuestas

1. `parsed` es ingenuo (naive), porque el texto no tiene offset. `start`, `local_end` y `utc_end` son conscientes (aware). `duration` es un `timedelta`, así que la pregunta no se le aplica.
2. `replace()` solo añade la etiqueta y conserva 09:30, lo cual es correcto porque sabemos que el texto usaba ese offset. Para convertir, el reloj debe cambiar, y `astimezone()` lo hace.
3. `.seconds` ignora los días: aquí es 14400, solo las 4 horas. La duración completa es 187200.
4. Una zona es un historial de reglas. São Paulo usó horario de verano hasta 2019 y podría volver a usarlo. `ZoneInfo("America/Sao_Paulo")` conoce esas reglas; un offset fijo, no.
