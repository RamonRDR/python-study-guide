# Flujo de Datos Entre Funciones: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../functions/09-data-flow-between-functions/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [temperature_pipeline.py](temperature_pipeline.py).

```python
MIN_TEMPERATURE = -50
MAX_TEMPERATURE = 50


def clamp_temperature(temperature: int) -> int:
    return max(MIN_TEMPERATURE, min(temperature, MAX_TEMPERATURE))


def classify_temperature(temperature: int) -> str:
    if temperature >= 30:
        return "hot"
    if temperature < 10:
        return "cold"
    return "mild"


def build_temperature_report(city: str, temperature: int) -> str:
    clamped_temperature = clamp_temperature(temperature)
    category = classify_temperature(clamped_temperature)
    return f"{city}: {clamped_temperature} degrees ({category})"


print(build_temperature_report("Aurora", 75))
print(build_temperature_report("Lagoon", 22))
print(build_temperature_report("Frosthaven", -80))
```

### Salida

```text
Aurora: 50 degrees (hot)
Lagoon: 22 degrees (mild)
Frosthaven: -50 degrees (cold)
```

## Flujo de los datos

Para Aurora: `75` → `clamp_temperature()` → `50` → `classify_temperature()` → `"hot"` → el texto final. La ciudad va directamente al texto final.

## Por qué funciona

- `min()` aplica el límite superior y `max()` el inferior. Dos instrucciones `if` también son correctas.
- El informe usa el valor limitado en los dos lugares. Usar el original en el texto mostraría 75 con una categoría calculada a partir de 50.
- El límite oculta un posible error del sensor. En un sistema real, registra también que el valor se cambió.
