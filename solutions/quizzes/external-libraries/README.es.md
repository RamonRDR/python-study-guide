# Bibliotecas Externas: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `dataframe-labeled-table`

Un DataFrame de pandas es una tabla bidimensional con filas y columnas etiquetadas.

**Respuesta:** verdadero

**Por qué:** Columnas diferentes pueden tener dtypes diferentes; ambos ejes tienen etiquetas.

**Lección:** [pandas: Trabajando con Datos Tabulares](../../../external-libraries/01-pandas/README.es.md)

## `pandas-label-selection`

Completa \_\_\_\_ con el accesor de pandas para seleccionar filas y columnas por etiquetas. Introduce solo su nombre.

```python
import pandas as pd
table = pd.DataFrame({"amount": [10, 20]}, index=["x", "y"])
value = table.____["y", "amount"]
```

**Respuesta:** `loc`

**Por qué:** loc usa etiquetas de filas y columnas, mientras iloc usa posiciones.

**Lección:** [pandas: Trabajando con Datos Tabulares](../../../external-libraries/01-pandas/README.es.md)

## `pandas-merge-cardinality`

Los pedidos pueden repetir customer\_id, pero clientes debe contener exactamente una fila por clave. ¿Qué validación de merge detecta claves duplicadas a la derecha permitiendo pedidos repetidos?

- validate="one\_to\_one"
- validate="one\_to\_many"
- validate="many\_to\_many"
- validate="many\_to\_one"

**Respuesta:** validate="many\_to\_one"

**Por qué:** many\_to\_one permite claves repetidas a la izquierda y comprueba unicidad a la derecha. No garantiza coincidencia para cada clave izquierda.

**Lección:** [pandas: Trabajando con Datos Tabulares](../../../external-libraries/01-pandas/README.es.md)

## `openpyxl-formula-not-engine`

Escribir una fórmula SUM de Excel mediante openpyxl calcula automáticamente su resultado actual en Python.

**Respuesta:** falso

**Por qué:** openpyxl lee y escribe fórmulas, pero no es un motor de cálculo de Excel.

**Lección:** [openpyxl: Automatizando Libros de Excel](../../../external-libraries/02-openpyxl/README.es.md)

## `openpyxl-xlsx-format`

¿Qué extensión de libro está entre los formatos Office Open XML admitidos por openpyxl?

- xls
- xlsx
- xlsb
- csv

**Respuesta:** xlsx

**Por qué:** xlsx es un formato Office Open XML; xls heredado y xlsb requieren otras herramientas.

**Lección:** [openpyxl: Automatizando Libros de Excel](../../../external-libraries/02-openpyxl/README.es.md)

## `requests-explicit-timeout`

Requests no aplica timeout por defecto cuando no se proporciona explícitamente.

**Respuesta:** verdadero

**Por qué:** Proporciona un timeout apropiado para evitar esperas indefinidas de actividad de red.

**Lección:** [requests: Consumiendo APIs HTTP](../../../external-libraries/03-requests/README.es.md)

## `requests-json-not-success`

Un servidor responde HTTP 404 con cuerpo de error JSON válido. response.json() funciona. ¿Qué se concluye?

- La solicitud tuvo éxito porque se analizó JSON.
- Comprobar el status HTTP por separado.
- Un 404 no puede contener JSON.
- El análisis JSON repite la solicitud.

**Respuesta:** Comprobar el status HTTP por separado.

**Por qué:** El análisis JSON y el éxito HTTP son comprobaciones separadas. El 404 sigue siendo un fallo HTTP para una solicitud que exige éxito.

**Lección:** [requests: Consumiendo APIs HTTP](../../../external-libraries/03-requests/README.es.md)

## `pytest-collect-only`

Un job de CI está verde, pero parece faltar una prueba esperada. ¿Qué comando lista las pruebas recopiladas sin ejecutarlas?

- python -m pytest -q
- python -m pytest
- python -m pytest --collect-only
- python -m pytest -x

**Respuesta:** python -m pytest --collect-only

**Por qué:** La opción --collect-only muestra la colección sin ejecutar las pruebas.

**Lección:** [pytest: Ingeniería de Pruebas Automatizadas](../../../external-libraries/04-pytest/README.es.md)
