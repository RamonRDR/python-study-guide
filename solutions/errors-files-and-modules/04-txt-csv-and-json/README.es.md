# Trabajar con TXT, CSV y JSON: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../errors-files-and-modules/04-txt-csv-and-json/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_export.py](study_export.py).

```python
import csv
import json

FIELDS = ["topic", "score", "complete"]
BOOLEAN_TEXT = {"True": True, "False": False}

records = [
    {"topic": "files", "score": 92, "complete": True},
    {"topic": "programação, parte 1", "score": 80, "complete": True},
    {"topic": "imports", "score": 65, "complete": False},
]


def convert_row(row: dict[str, str]) -> dict[str, str | int | bool]:
    if row["complete"] not in BOOLEAN_TEXT:
        raise ValueError(f"unexpected boolean text: {row['complete']!r}")
    return {
        "topic": row["topic"],
        "score": int(row["score"]),
        "complete": BOOLEAN_TEXT[row["complete"]],
    }


with open("study.csv", "w", encoding="utf-8", newline="") as csv_file:
    writer = csv.DictWriter(csv_file, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(records)

with open("study.csv", "r", encoding="utf-8", newline="") as csv_file:
    converted = [convert_row(row) for row in csv.DictReader(csv_file)]

with open("study.json", "w", encoding="utf-8") as json_file:
    json.dump(converted, json_file, ensure_ascii=False, indent=2)

with open("study.json", "r", encoding="utf-8") as json_file:
    loaded = json.load(json_file)

print("Same data:", loaded == records)
for record in loaded:
    if record["score"] >= 80:
        print(record["topic"])
```

### Salida

```text
Same data: True
files
programação, parte 1
```

## Por qué funciona

- El programa escribe `True` en el CSV como texto. El mapeo acepta solo los dos textos conocidos, y cualquier otro detiene el programa con un error claro.
- JSON conserva números y booleanos, así que `json.load()` no necesita conversión. La comparación muestra que no se perdió nada.

## Respuestas

1. El módulo `csv` escribe sus propios finales de línea. Sin `newline=""`, Windows añadiría otro carácter y podrían aparecer líneas en blanco.
2. CSV no tiene tipos: todo valor leído es texto. `"92" >= 80` lanzaría `TypeError`.
3. Cualquier texto no vacío es verdadero, así que `bool("False")` es `True`.
4. `json.JSONDecodeError`, que es un tipo de `ValueError`.
5. Cortaría la nota en cada coma, también dentro de las comillas. El segundo tema del ejemplo muestra el problema.
6. `DictReader` y `json.load()` hacen el parsing: convierten texto en una estructura. `convert_row()` valida: aplica las reglas de este programa.
