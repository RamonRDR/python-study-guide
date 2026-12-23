# Textos y Números: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `string-negative-index`

El índice -1 de una cadena no vacía lee su primer carácter.

**Respuesta:** falso

**Por qué:** Los índices negativos cuentan desde el final; -1 selecciona el último carácter.

**Lección:** [Creación e indexación de strings](../../../strings-and-numbers/01-string-creation-and-indexing/README.es.md)

## `string-slice-exclusive-stop`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print("planet"[1:4])
```

**Respuesta, la salida exacta:**

```text
lan
```

**Por qué:** Se seleccionan los índices 1 a 3; el índice 4 queda excluido.

**Lección:** [Creación e indexación de strings](../../../strings-and-numbers/01-string-creation-and-indexing/README.es.md)

## `string-zero-index`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print("orbit"[0])
```

**Respuesta, la salida exacta:**

```text
o
```

**Por qué:** El índice 0 lee el primer carácter.

**Lección:** [Creación e indexación de strings](../../../strings-and-numbers/01-string-creation-and-indexing/README.es.md)

## `replace-does-not-mutate`

Llamar a text.replace("a", "b") sin asignar su resultado cambia la cadena original referenciada por text.

**Respuesta:** falso

**Por qué:** replace devuelve la cadena transformada; la cadena original es inmutable.

**Lección:** [Métodos comunes de strings](../../../strings-and-numbers/02-common-string-methods/README.es.md)

## `split-preserves-empty-fields`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
parts = "red||blue".split("|")
print("/".join(parts))
```

**Respuesta, la salida exacta:**

```text
red//blue
```

**Por qué:** Un separador explícito conserva el campo vacío entre delimitadores adyacentes; join inserta / entre los tres campos.

**Lección:** [Métodos comunes de strings](../../../strings-and-numbers/02-common-string-methods/README.es.md)

## `strip-surrounding-whitespace`

Sustituye \_\_\_\_ por el método de cadena que elimina espacios en blanco de ambos extremos por defecto. Introduce solo el nombre del método.

```python
clean = "  blue sky  ".____()
```

**Respuesta:** `strip`

**Por qué:** strip() elimina espacios en blanco de alrededor, no el espacio interior.

**Lección:** [Métodos comunes de strings](../../../strings-and-numbers/02-common-string-methods/README.es.md)

## `division-zero-error`

¿Qué excepción produce esta expresión?

```python
print(5 / 0)
```

- TypeError
- ZeroDivisionError
- ValueError
- NameError

**Respuesta:** ZeroDivisionError

**Por qué:** La división por cero produce ZeroDivisionError.

**Lección:** [int, float y bool](../../../strings-and-numbers/03-int-float-and-bool/README.es.md)

## `negative-floor-remainder`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print(-8 // 3, -8 % 3)
```

**Respuesta, la salida exacta:**

```text
-3 1
```

**Por qué:** La división por piso redondea hacia infinito negativo: -8 // 3 es -3. El resto correspondiente es 1, pues -8 = (-3) × 3 + 1.

**Lección:** [int, float y bool](../../../strings-and-numbers/03-int-float-and-bool/README.es.md)

## `positive-remainder`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print(17 % 5)
```

**Respuesta, la salida exacta:**

```text
2
```

**Por qué:** 17 = 5 × 3 + 2; % devuelve 2.

**Lección:** [int, float y bool](../../../strings-and-numbers/03-int-float-and-bool/README.es.md)

## `true-division-integers`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print(8 / 4)
```

**Respuesta, la salida exacta:**

```text
2.0
```

**Por qué:** La división verdadera de 8 por 4 produce el float 2.0 aunque el cociente sea entero.

**Lección:** [int, float y bool](../../../strings-and-numbers/03-int-float-and-bool/README.es.md)

## `absolute-distance-zero`

Sustituye \_\_\_\_ por la función incorporada que devuelve la magnitud de este entero negativo. Introduce solo el nombre de la función.

```python
magnitude = ____(-11)
```

**Respuesta:** `abs`

**Por qué:** abs(-11) devuelve 11, la distancia a cero.

**Lección:** [Funciones numéricas incorporadas](../../../strings-and-numbers/04-numeric-builtins/README.es.md)

## `round-ties-to-even`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print(round(6.5))
print(round(7.5))
```

**Respuesta, la salida exacta:**

```text
6
8
```

**Por qué:** En empates exactos, round elige el entero par más cercano: 6 y 8.

**Lección:** [Funciones numéricas incorporadas](../../../strings-and-numbers/04-numeric-builtins/README.es.md)
