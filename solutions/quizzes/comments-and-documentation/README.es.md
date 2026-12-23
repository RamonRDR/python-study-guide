# Comentarios, Documentación y Código Limpio: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `hash-inside-string`

Un # dentro de una cadena Python entre comillas inicia un comentario.

**Respuesta:** falso

**Por qué:** Una almohadilla dentro de una cadena forma parte de ella; fuera puede iniciar un comentario.

**Lección:** [Comentarios en Python](../../../comments-and-documentation/01-comments/README.es.md)

## `docstring-first-statement`

Un literal de cadena usado como primera sentencia de una función se convierte en su docstring.

**Respuesta:** verdadero

**Por qué:** Python reconoce una docstring por su posición, no solo por las comillas triples.

**Lección:** [Docstrings en Python](../../../comments-and-documentation/02-docstrings/README.es.md)

## `docstring-runtime-attribute`

Completa \_\_\_\_ con el nombre exacto del atributo que expone la docstring de la función. Introduce solo el nombre del atributo.

```python
def ping():
    """Check availability."""
    return True

description = ping.____
```

**Respuesta:** `__doc__`

**Por qué:** \_\_doc\_\_ expone la docstring como cadena cuando existe.

**Lección:** [Docstrings en Python](../../../comments-and-documentation/02-docstrings/README.es.md)

## `name-with-explicit-unit`

Un valor de tiempo de espera se almacena en milisegundos. ¿Qué nombre explicita mejor la unidad?

- timeout
- timeout\_ms
- timeout\_seconds
- number

**Respuesta:** timeout\_ms

**Por qué:** timeout\_ms registra significado y representación, reduciendo confusión de unidades.

**Lección:** [Nombres significativos y código autoexplicativo](../../../comments-and-documentation/03-meaningful-names/README.es.md)

## `task-marker-no-runtime`

Un comentario TODO programa automáticamente una tarea Python durante la ejecución.

**Respuesta:** falso

**Por qué:** TODO es una convención humana/de herramientas, no comportamiento del intérprete.

**Lección:** [Marcadores de tareas y seguimiento técnico](../../../comments-and-documentation/04-task-markers/README.es.md)

## `log-fallback-level`

Un servicio usa datos en caché tras un fallo recuperable y continúa con capacidad reducida. ¿Qué nivel de logging encaja mejor en la guía?

- DEBUG
- INFO
- CRITICAL
- WARNING

**Respuesta:** WARNING

**Por qué:** WARNING señala un evento que merece atención cuando la ejecución puede continuar, como un fallback.

**Lección:** [Comentarios frente a Logging en Python](../../../comments-and-documentation/05-comments-vs-logging/README.es.md)

## `none-check-preserve-zero`

Un conteo opcional puede ser None o un entero no negativo. Cero es válido. ¿Qué prueba detecta ausencia sin confundirla con cero?

- if not count:
- if count == 0:
- if count is None:
- if count is not None:

**Respuesta:** if count is None:

**Por qué:** La identidad con None prueba específicamente el centinela. La prueba de valor de verdad también trata cero como falsy.

**Lección:** [PEP 8 y legibilidad en Python](../../../comments-and-documentation/06-pep8-and-readability/README.es.md)

## `pep8-guidance-not-syntax`

Omitir las dos líneas en blanco recomendadas entre funciones válidas a nivel de módulo es por sí solo un error de sintaxis Python.

**Respuesta:** falso

**Por qué:** PEP 8 orienta el estilo; el intérprete no rechaza por sí solo esa disposición.

**Lección:** [PEP 8 y legibilidad en Python](../../../comments-and-documentation/06-pep8-and-readability/README.es.md)
