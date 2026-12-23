# Fluxo de Dados Entre Funções: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../functions/09-data-flow-between-functions/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [temperature_pipeline.py](temperature_pipeline.py).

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

### Saída

```text
Aurora: 50 degrees (hot)
Lagoon: 22 degrees (mild)
Frosthaven: -50 degrees (cold)
```

## Fluxo dos dados

Para Aurora: `75` → `clamp_temperature()` → `50` → `classify_temperature()` → `"hot"` → o texto final. A cidade vai direto para o texto final.

## Por que funciona

- `min()` aplica o limite de cima e `max()` o de baixo. Duas instruções `if` também estão corretas.
- O relatório usa o valor limitado nos dois lugares. Usar o original no texto mostraria 75 com uma categoria calculada a partir de 50.
- O limite esconde um possível erro do sensor. Em um sistema real, registre também que o valor foi alterado.
