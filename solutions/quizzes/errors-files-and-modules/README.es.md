# Errores, Archivos y Módulos: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `catch-invalid-integer`

¿Qué excepción debe capturar el handler para int("oak")?

- TypeError
- ValueError
- NameError
- IndexError

**Respuesta:** ValueError

**Por qué:** La entrada es texto de valor numérico inválido, por lo que int lanza ValueError.

**Lección:** [Manejo de Excepciones con try, except, else y finally](../../../errors-files-and-modules/01-try-except-else-finally/README.es.md)

## `finally-propagates-unhandled`

Un bloque try lanza ZeroDivisionError. Ningún handler coincide y finally termina normalmente. ¿Qué ocurre?

- La excepción se suprime silenciosamente.
- Se omite la limpieza.
- La limpieza se ejecuta y luego la excepción se propaga.
- El bloque try se reinicia.

**Respuesta:** La limpieza se ejecuta y luego la excepción se propaga.

**Por qué:** La limpieza se ejecuta y después la excepción no manejada se propaga. finally no es por sí mismo un handler.

**Lección:** [Manejo de Excepciones con try, except, else y finally](../../../errors-files-and-modules/01-try-except-else-finally/README.es.md)

## `try-else-success-only`

La cláusula else de try se ejecuta cuando su bloque try termina normalmente, sin excepción ni salida anticipada del flujo.

**Respuesta:** verdadero

**Por qué:** else representa finalización normal del bloque protegido, no manejo exitoso de una excepción.

**Lección:** [Manejo de Excepciones con try, except, else y finally](../../../errors-files-and-modules/01-try-except-else-finally/README.es.md)

## `raise-keyword`

Completa \_\_\_\_ con la palabra clave que lanza explícitamente la excepción. Introduce solo la palabra clave.

```python
____ ValueError("invalid quantity")
```

**Respuesta:** `raise`

**Por qué:** raise transfiere control al lanzar la instancia de excepción especificada.

**Lección:** [Lanzar Excepciones y Crear Excepciones Personalizadas](../../../errors-files-and-modules/02-raise-and-custom-exceptions/README.es.md)

## `value-error-contract`

Un porcentaje acepta enteros de 0 a 100; quien llama proporciona el entero 140. ¿Qué excepción incorporada expresa mejor la violación del contrato de valor?

- ValueError
- TypeError
- KeyError
- ImportError

**Respuesta:** ValueError

**Por qué:** El tipo es aceptable, pero el valor concreto es inválido para el contrato: ValueError.

**Lección:** [Lanzar Excepciones y Crear Excepciones Personalizadas](../../../errors-files-and-modules/02-raise-and-custom-exceptions/README.es.md)

## `append-preserve-existing-file`

Debes añadir una línea a un archivo de texto existente sin sustituir su contenido. ¿Qué modo de open encaja?

- r
- w
- a
- x

**Respuesta:** a

**Por qué:** El modo a añade nuevas escrituras al final, a diferencia de w que trunca un archivo existente.

**Lección:** [Abrir Archivos de Forma Segura con open() y with](../../../errors-files-and-modules/03-open-and-with/README.es.md)

## `open-returns-file`

open(path, "r") devuelve un objeto archivo en lugar de devolver inmediatamente todo el texto.

**Respuesta:** verdadero

**Por qué:** Lee el objeto archivo devuelto para obtener el texto.

**Lección:** [Abrir Archivos de Forma Segura con open() y with](../../../errors-files-and-modules/03-open-and-with/README.es.md)

## `csv-quoted-comma`

Una fila CSV es 17,"North, East". El texto entre comillas es un campo. ¿Qué enfoque conserva los dos campos?

- line.split(',')
- Quitar primero todas las comillas.
- Separar por espacios en blanco.
- Usar csv.reader.

**Respuesta:** Usar csv.reader.

**Por qué:** Un analizador CSV entiende campos entre comillas; split por comas no.

**Lección:** [Trabajar con TXT, CSV y JSON](../../../errors-files-and-modules/04-txt-csv-and-json/README.es.md)

## `extension-does-not-parse`

Abrir un archivo llamado profile.json devuelve automáticamente un diccionario Python analizado.

**Respuesta:** falso

**Por qué:** La extensión comunica intención; un analizador JSON debe interpretar su contenido.

**Lección:** [Trabajar con TXT, CSV y JSON](../../../errors-files-and-modules/04-txt-csv-and-json/README.es.md)

## `import-alias-keyword`

Sustituye \_\_\_\_ por la palabra clave que vincula el módulo importado al alias stats. Introduce solo la palabra clave.

```python
import statistics ____ stats
result = stats.mean([2, 4])
```

**Respuesta:** `as`

**Por qué:** as vincula el módulo importado bajo un nombre local explícito.

**Lección:** [Organizar Código con Imports, Módulos y Paquetes](../../../errors-files-and-modules/05-imports-modules-and-packages/README.es.md)

## `import-initialization-side-effect`

Un módulo reutilizable contiene print a nivel superior sin protección. ¿Qué puede ocurrir al importarlo por primera vez en un intérprete nuevo?

- El código de nivel superior nunca se ejecuta.
- El print puede ejecutarse durante la inicialización del módulo.
- Todos los cuerpos de funciones se ejecutan automáticamente.
- Solo se comprueba la sintaxis; no se ejecuta código.

**Respuesta:** El print puede ejecutarse durante la inicialización del módulo.

**Por qué:** Import inicializa el módulo ejecutando código de nivel superior cuando es necesario; puede imprimir antes de una llamada explícita a una función.

**Lección:** [Organizar Código con Imports, Módulos y Paquetes](../../../errors-files-and-modules/05-imports-modules-and-packages/README.es.md)

## `python-source-module`

Un archivo .py ordinario con definiciones y sentencias puede servir como módulo Python.

**Respuesta:** verdadero

**Por qué:** Un módulo fuente es un archivo con sentencias y definiciones Python.

**Lección:** [Organizar Código con Imports, Módulos y Paquetes](../../../errors-files-and-modules/05-imports-modules-and-packages/README.es.md)
