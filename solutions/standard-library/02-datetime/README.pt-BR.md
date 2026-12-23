# Trabalhando com Datas e Cálculos de Tempo Usando `datetime`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../standard-library/02-datetime/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [schedule_shift.py](schedule_shift.py).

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

### Saída

```text
Local: 2026-10-17T13:30:00-03:00
UTC: 2026-10-17T16:30:00+00:00
Duration in seconds: 187200.0
Formatted UTC: 2026-10-17 16:30
Same instant: True
```

## Por que funciona

- `09:30` mais 4 horas são `13:30`, dois dias depois. Em UTC, o relógio marca três horas a mais: `16:30`.
- A última linha é `True`: os dois objetos mostram relógios diferentes para o mesmo instante.

## Respostas

1. `parsed` é ingênuo (naive), porque o texto não tem offset. `start`, `local_end` e `utc_end` são conscientes (aware). `duration` é um `timedelta`, então a pergunta não se aplica a ele.
2. `replace()` só anexa a etiqueta e mantém 09:30, o que está certo porque sabemos que o texto usava esse offset. Para converter, o relógio precisa mudar, e `astimezone()` faz isso.
3. `.seconds` ignora os dias: aqui é 14400, só as 4 horas. A duração completa é 187200.
4. Um fuso é um histórico de regras. São Paulo usou horário de verão até 2019 e pode voltar a usar. `ZoneInfo("America/Sao_Paulo")` conhece essas regras; um offset fixo, não.
