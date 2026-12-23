# Flujo del Programa: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `boolean-precedence`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print(not False and False or True)
```

**Respuesta, la salida exacta:**

```text
True
```

**Por qué:** not False es True, luego True and False es False; el or True final hace que el resultado sea True.

**Lección:** [Condiciones, Comparaciones y Lógica Booleana](../../../program-flow/01-conditions-comparisons-and-boolean-logic/README.es.md)

## `chained-comparison-boundary`

La expresión 2 \<= 2 \< 5 es True.

**Respuesta:** verdadero

**Por qué:** La primera comparación incluye igualdad; la segunda es estricta. Ambas se cumplen.

**Lección:** [Condiciones, Comparaciones y Lógica Booleana](../../../program-flow/01-conditions-comparisons-and-boolean-logic/README.es.md)

## `short-circuit-operand-result`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
print(0 and 9 / 0)
print("" or "ready")
```

**Respuesta, la salida exacta:**

```text
0
ready
```

**Por qué:** 0 es falsy, así que and devuelve 0 sin dividir. La cadena vacía es falsy, así que or devuelve la cadena alternativa.

**Lección:** [Condiciones, Comparaciones y Lógica Booleana](../../../program-flow/01-conditions-comparisons-and-boolean-logic/README.es.md)

## `conditional-chain-one-branch`

En una sola cadena if/elif, cada condición truthy ejecuta su rama.

**Respuesta:** falso

**Por qué:** Se selecciona la primera rama truthy y se omite el resto de la cadena.

**Lección:** [if, elif y else](../../../program-flow/02-if-elif-and-else/README.es.md)

## `overlapping-threshold-order`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
points = 25
if points >= 10:
    print("basic")
elif points >= 20:
    print("advanced")
```

**Respuesta, la salida exacta:**

```text
basic
```

**Por qué:** El umbral más amplio >= 10 coincide primero, por lo que la rama posterior >= 20 no se alcanza.

**Lección:** [if, elif y else](../../../program-flow/02-if-elif-and-else/README.es.md)

## `match-guard-fallthrough`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
event = ("size", 3)
match event:
    case ("size", amount) if amount >= 5:
        print("large", amount)
    case ("size", amount):
        print("small", amount)
    case _:
        print("unknown")
```

**Respuesta, la salida exacta:**

```text
small 3
```

**Por qué:** La tupla coincide con el primer patrón, pero 3 no cumple el guard >= 5. El segundo patrón de tupla coincide y produce small 3.

**Lección:** [match y case: Coincidencia de Patrones Estructurales](../../../program-flow/03-match-and-case/README.es.md)

## `match-or-alternatives`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
match "retry":
    case "repeat" | "retry":
        print("again")
    case _:
        print("other")
```

**Respuesta, la salida exacta:**

```text
again
```

**Por qué:** El patrón OR coincide con cualquiera de los literales. retry coincide con la segunda alternativa.

**Lección:** [match y case: Coincidencia de Patrones Estructurales](../../../program-flow/03-match-and-case/README.es.md)

## `match-wildcard`

Sustituye \_\_\_\_ por el patrón comodín que coincide con cualquier sujeto restante sin vincular un nombre. Introduce solo el símbolo.

```python
match "pause":
    case "start":
        result = "go"
    case ____:
        result = "other"
```

**Respuesta:** `_`

**Por qué:** El guion bajo \_ es el patrón comodín; no captura un nombre.

**Lección:** [match y case: Coincidencia de Patrones Estructurales](../../../program-flow/03-match-and-case/README.es.md)

## `for-accumulator-initial-value`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
total = 10
for value in [2, 3, 4]:
    total += value
print(total)
```

**Respuesta, la salida exacta:**

```text
19
```

**Por qué:** El acumulador empieza en 10, luego suma 2, 3 y 4, llegando a 19.

**Lección:** [Bucles for e Iteración](../../../program-flow/04-for-loops-and-iteration/README.es.md)

## `for-item-driven`

Un bucle for de Python puede procesar directamente cada elemento de una lista, sin mantener manualmente un índice numérico.

**Respuesta:** verdadero

**Por qué:** for obtiene el siguiente elemento del iterable y lo vincula al objetivo.

**Lección:** [Bucles for e Iteración](../../../program-flow/04-for-loops-and-iteration/README.es.md)

## `enumerate-default-start`

enumerate(items) comienza su cuenta en 1 cuando no se proporciona start.

**Respuesta:** falso

**Por qué:** El inicio predeterminado es 0; start=1 es una alternativa explícita.

**Lección:** [range(), enumerate() y zip()](../../../program-flow/05-range-enumerate-and-zip/README.es.md)

## `range-stop`

Predice la salida estándar exacta. Escribe cada número impreso en su propia línea, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
for number in range(2, 6, 2):
    print(number)
```

**Respuesta, la salida exacta:**

```text
2
4
```

**Por qué:** La progresión empieza en 2 y avanza de 2 en 2. Imprime 2 y 4. El límite stop 6 queda excluido aunque sea múltiplo del paso.

**Lección:** [range(), enumerate() y zip()](../../../program-flow/05-range-enumerate-and-zip/README.es.md)

## `while-initial-false`

Si la condición de while es inicialmente falsa, su cuerpo todavía se ejecuta una vez.

**Respuesta:** falso

**Por qué:** while comprueba antes de cada ejecución, incluida la primera; una condición inicialmente falsa significa cero ejecuciones del cuerpo.

**Lección:** [Bucles while y Repetición Guiada por Estado](../../../program-flow/06-while-loops-and-state-driven-repetition/README.es.md)

## `while-state-overshoot`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
value = 1
while value < 8:
    value += 3
print(value)
```

**Respuesta, la salida exacta:**

```text
10
```

**Por qué:** La condición es verdadera en 1, 4 y 7. El siguiente valor es 10, que no cumple la condición; el valor final impreso es 10.

**Lección:** [Bucles while y Repetición Guiada por Estado](../../../program-flow/06-while-loops-and-state-driven-repetition/README.es.md)

## `loop-else-break-versus-continue`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
for n in [1, 2, 3]:
    if n == 2:
        continue
    print(n)
else:
    print("done")
for n in [1, 2, 3]:
    if n == 2:
        break
    print(n)
else:
    print("done")
```

**Respuesta, la salida exacta:**

```text
1
3
done
1
```

**Por qué:** El primer bucle omite 2 y se agota normalmente, por lo que imprime done. El segundo termina en 2 con break, omitiendo su else.

**Lección:** [break, continue y else de Bucles](../../../program-flow/07-break-continue-and-loop-else/README.es.md)

## `combined-classification-loop`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
for value in [-2, 0, 5]:
    if value < 0:
        print("low")
    elif value == 0:
        print("zero")
    else:
        print("high")
```

**Respuesta, la salida exacta:**

```text
low
zero
high
```

**Por qué:** Cada elemento recibe una etiqueta: -2 es low, 0 es zero y 5 es high. El bucle procesa todos en orden.

**Lección:** [Elegir y Combinar el Flujo del Programa](../../../program-flow/08-choosing-and-combining-program-flow/README.es.md)
