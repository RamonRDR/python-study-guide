# Fundamentos: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `source-file-extension`

Un archivo .py suele almacenar código fuente de Python.

**Respuesta:** verdadero

**Por qué:** La extensión identifica el formato habitual del archivo fuente; el intérprete ejecuta su contenido.

**Lección:** [Cómo Python ejecuta un programa](../../../fundamentals/01-how-python-runs-a-program/README.es.md)

## `input-digits-text`

Cuando input() lee los caracteres 42 escritos por el usuario, devuelve la cadena "42" sin convertirla en entero.

**Respuesta:** verdadero

**Por qué:** input() devuelve texto; la conversión numérica requiere otra operación.

**Lección:** [print() e input()](../../../fundamentals/02-print-and-input/README.es.md)

## `print-custom-separator`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print("A", "B", sep="/")
```

**Respuesta, la salida exacta:**

```text
A/B
```

**Por qué:** sep inserta / entre los dos valores; el final predeterminado sigue siendo un salto de línea.

**Lección:** [print() e input()](../../../fundamentals/02-print-and-input/README.es.md)

## `print-literal`

Predice la salida estándar exacta. Introduce el texto sin comillas e incluye el salto de línea final. Los finales de línea se normalizan a LF.

```python
print("Ready")
```

**Respuesta, la salida exacta:**

```text
Ready
```

**Por qué:** print() muestra el contenido de la cadena, no las comillas del código fuente. Por defecto añade un salto de línea.

**Lección:** [print() e input()](../../../fundamentals/02-print-and-input/README.es.md)

## `assignment-symbol`

Sustituye solo \_\_\_\_ por el operador de asignación. Introduce únicamente el símbolo, sin espacios.

```python
score ____ 8
```

**Respuesta:** `=`

**Por qué:** = vincula el valor evaluado a la derecha con el nombre de la izquierda.

**Lección:** [Variables y nombres](../../../fundamentals/03-variables-and-naming/README.es.md)

## `reassignment-order`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
score = 4
score = score + 3
print(score)
```

**Respuesta, la salida exacta:**

```text
7
```

**Por qué:** El lado derecho usa el score anterior 4; su resultado 7 se asigna de nuevo a score antes de imprimir.

**Lección:** [Variables y nombres](../../../fundamentals/03-variables-and-naming/README.es.md)

## `decimal-literal-type`

El literal 2.5 crea un valor de tipo float.

**Respuesta:** verdadero

**Por qué:** Un literal numérico con punto decimal como 2.5 es un valor de punto flotante.

**Lección:** [Tipos de datos incorporados](../../../fundamentals/04-built-in-data-types/README.es.md)

## `quoted-digits-type`

¿Cuál es el tipo incorporado del literal "12"?

- int
- float
- str
- bool

**Respuesta:** str

**Por qué:** Las comillas crean una cadena aunque sus caracteres sean dígitos.

**Lección:** [Tipos de datos incorporados](../../../fundamentals/04-built-in-data-types/README.es.md)

## `bool-int-exact-versus-compatible`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print(isinstance(True, int))
print(type(True) is int)
print(type(True) is bool)
```

**Respuesta, la salida exacta:**

```text
True
False
True
```

**Por qué:** bool es subclase de int, por lo que isinstance(True, int) es verdadero, pero type(True) is int es falso. El tipo exacto es bool.

**Lección:** [type() e isinstance()](../../../fundamentals/05-type-and-isinstance/README.es.md)

## `exact-type-function`

Sustituye solo \_\_\_\_ por la función incorporada que informa del tipo exacto de value en runtime. Introduce su nombre sin paréntesis ni espacios.

```python
value = 9
kind = ____(value)
```

**Respuesta:** `type`

**Por qué:** type(value) devuelve su objeto de tipo exacto; isinstance() comprueba compatibilidad con un tipo proporcionado.

**Lección:** [type() e isinstance()](../../../fundamentals/05-type-and-isinstance/README.es.md)

## `integer-text-conversion`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print(int("14") + 1)
```

**Respuesta, la salida exacta:**

```text
15
```

**Por qué:** int convierte la cadena en el entero 14, por lo que la suma produce 15.

**Lección:** [Conversión de tipos](../../../fundamentals/06-type-conversion/README.es.md)

## `nonempty-false-text`

bool("False") devuelve False porque interpreta la palabra inglesa.

**Respuesta:** falso

**Por qué:** bool comprueba el valor de verdad en lugar de interpretar palabras. Una cadena no vacía es verdadera en esa prueba.

**Lección:** [Conversión de tipos](../../../fundamentals/06-type-conversion/README.es.md)
