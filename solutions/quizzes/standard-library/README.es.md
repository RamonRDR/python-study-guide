# Biblioteca Estándar: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `relative-path-working-directory`

Una ruta relativa siempre se interpreta respecto al archivo fuente .py, independientemente del directorio de trabajo del proceso.

**Respuesta:** falso

**Por qué:** Las rutas relativas normalmente usan el directorio de trabajo actual, que puede diferir del directorio del script.

**Lección:** [Trabajar con Rutas del Sistema de Archivos Usando pathlib](../../../standard-library/01-pathlib/README.es.md)

## `timedelta-duration`

¿Qué tipo de datetime representa una duración de dos días y tres horas, y no una fecha del calendario?

- date
- timedelta
- datetime
- time

**Respuesta:** timedelta

**Por qué:** timedelta representa una duración y permite aritmética de fechas/datetimes.

**Lección:** [Trabajar con Fechas y Cálculos de Tiempo Usando datetime](../../../standard-library/02-datetime/README.es.md)

## `json-dumps-text-not-bytes`

Completa \_\_\_\_ con la función de json que serializa un diccionario Python a una cadena, sin abrir archivo. Introduce solo el nombre de la función.

```python
import json
text = json.____({"count": 2})
```

**Respuesta:** `dumps`

**Por qué:** dumps devuelve str; convertir a bytes requiere un paso separado de codificación.

**Lección:** [Controlando Contratos de Serialización y Decodificación JSON](../../../standard-library/03-json/README.es.md)

## `csv-convert-before-validation`

Un csv.reader ordinario proporciona el campo "007". Es un identificador de producto cuyos ceros iniciales importan. ¿Qué debe hacer la aplicación?

- Convertirlo a int.
- Convertirlo a float.
- Conservar la cadena y validarla.
- Convertirlo a bool.

**Respuesta:** Conservar la cadena y validarla.

**Por qué:** El reader proporciona texto por defecto; consérvalo como cadena y valida el contrato del identificador.

**Lección:** [Controlando Dialectos CSV y Contratos de Texto Tabular](../../../standard-library/04-csv/README.es.md)

## `logging-handler-threshold`

Un logger acepta INFO y superiores; su único handler acepta WARNING y superiores. ¿Qué ocurre con un evento INFO sin otro enrutamiento ni filtros?

- El handler lo emite.
- Se convierte en WARNING.
- El logger lo rechaza antes de crear registro.
- El logger lo acepta, pero el handler lo rechaza.

**Respuesta:** El logger lo acepta, pero el handler lo rechaza.

**Por qué:** El logger puede crear el registro INFO, pero el handler lo rechaza por su umbral.

**Lección:** [Diseñando Pipelines de Logging y Contratos de Contexto en Runtime](../../../standard-library/05-logging/README.es.md)

## `counter-tally-purpose`

Counter está diseñado para asociar elementos hashables a sus conteos de ocurrencias.

**Respuesta:** verdadero

**Por qué:** Counter es una subclase de diccionario especializada en conteos.

**Lección:** [Contenedores Especializados y Contratos de Colecciones](../../../standard-library/06-collections/README.es.md)

## `chain-one-level`

Completa \_\_\_\_ con el método de chain que aplana un nivel del iterable de listas de forma lazy. Introduce solo su nombre.

```python
from itertools import chain
pages = [[2, 3], [], [4]]
items = list(chain.____(pages))
```

**Respuesta:** `from_iterable`

**Por qué:** chain.from\_iterable solicita cada iterable interno y produce sus elementos; no aplana recursivamente profundidad arbitraria.

**Lección:** [Diseñando Pipelines Lazy de Iteradores con itertools](../../../standard-library/07-itertools/README.es.md)

## `decimal-exact-input-boundary`

Un importe contable llega como texto exacto "0.1". ¿Qué conversión conserva el valor decimal previsto sin introducir antes representación binaria float?

- Decimal(float(text))
- Decimal.from\_float(float(text))
- Decimal(text)
- float(text)

**Respuesta:** Decimal(text)

**Por qué:** Decimal a partir del texto original representa un décimo directamente; Decimal(float(text)) y from\_float conservan el valor float binario ya redondeado.

**Lección:** [Diseñando Contratos de Precisión y Redondeo Decimal](../../../standard-library/08-decimal/README.es.md)

## `decimal-float-arithmetic-error`

¿Qué excepción produce esta suma numérica mixta?

```python
from decimal import Decimal
amount = Decimal("2.10") + 0.5
```

- ValueError
- TypeError
- ZeroDivisionError
- OverflowError

**Respuesta:** TypeError

**Por qué:** Decimal generalmente no admite aritmética ordinaria con float; esta suma lanza TypeError.

**Lección:** [Diseñando Contratos de Precisión y Redondeo Decimal](../../../standard-library/08-decimal/README.es.md)

## `os-getcwd-process-state`

os.getcwd() informa del directorio de trabajo actual del proceso.

**Respuesta:** verdadero

**Por qué:** El directorio de trabajo es estado del proceso y proporciona el contexto habitual para rutas relativas.

**Lección:** [Diseñando Operaciones de Sistema Operativo y Archivos con os y shutil](../../../standard-library/09-os-shutil/README.es.md)
