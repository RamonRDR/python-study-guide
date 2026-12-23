# Funciones: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `definition-body-delayed`

Ejecutar una sentencia def para una función ordinaria con cuerpo simple no ejecuta ese cuerpo; una llamada posterior puede ejecutarlo.

**Respuesta:** verdadero

**Por qué:** def crea y vincula la función; el cuerpo se ejecuta al llamarla.

**Lección:** [Definir y Llamar Funciones](../../../functions/01-defining-and-calling-functions/README.es.md)

## `missing-required-argument`

¿Qué categoría de error ocurre cuando este código llega a show\_city()?

```python
def show_city(city):
    print(city)

show_city()
```

- SyntaxError
- ValueError
- NameError
- TypeError

**Respuesta:** TypeError

**Por qué:** TypeError ocurre porque el parámetro obligatorio city no recibe un argumento. El cuerpo de la función no se ejecuta; una llamada como show\_city("Lima") proporciona el argumento ausente.

**Lección:** [Parámetros y Argumentos](../../../functions/02-parameters-and-arguments/README.es.md)

## `positional-argument-binding`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
def show_difference(left, right):
    print(left - right)

show_difference(8, 3)
```

**Respuesta, la salida exacta:**

```text
5
```

**Por qué:** El primer argumento se vincula a left y el segundo a right. 8 - 3 es 5.

**Lección:** [Parámetros y Argumentos](../../../functions/02-parameters-and-arguments/README.es.md)

## `implicit-none-return`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
def announce():
    print("ready")

result = announce()
print(result)
```

**Respuesta, la salida exacta:**

```text
ready
None
```

**Por qué:** La función imprime ready y llega al final sin expresión return. Su resultado es None, que luego imprime quien llama.

**Lección:** [Valores de Retorno](../../../functions/03-return-values/README.es.md)

## `return-keyword`

Sustituye solo \_\_\_\_ por la palabra clave de Python que devuelve el valor calculado a quien llama. Introduce únicamente la palabra clave, sin espacios.

```python
def double(number):
    ____ number * 2
```

**Respuesta:** `return`

**Por qué:** return envía la expresión evaluada a quien llama y termina la llamada actual. print mostraría un valor en su lugar.

**Lección:** [Valores de Retorno](../../../functions/03-return-values/README.es.md)

## `local-before-assignment`

¿Qué excepción incorporada más específica se produce al llamar a show()?

```python
amount = 3
def show():
    print(amount)
    amount = 7

show()
```

- NameError
- TypeError
- UnboundLocalError
- ValueError

**Respuesta:** UnboundLocalError

**Por qué:** La asignación hace que amount sea local en toda la función. La lectura anterior no está vinculada, así que Python produce UnboundLocalError, subclase de NameError.

**Lección:** [Alcance](../../../functions/04-scope/README.es.md)

## `local-binding-shadow`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
amount = 3
def show():
    amount = 7
    print(amount)

show()
print(amount)
```

**Respuesta, la salida exacta:**

```text
7
3
```

**Por qué:** La asignación dentro de show() crea una vinculación local; el valor del módulo sigue siendo 3.

**Lección:** [Alcance](../../../functions/04-scope/README.es.md)

## `type-hints-runtime`

Python rechaza automáticamente toda llamada a una función en la que un argumento no coincide con su type hint, incluso sin una comprobación explícita en runtime.

**Respuesta:** falso

**Por qué:** Falso. Las type hints describen los tipos previstos y pueden apoyar el análisis estático, pero Python no las impone por sí solo. El cuerpo de la función aún puede lanzar una excepción por otro motivo.

**Lección:** [Type Hints](../../../functions/05-type-hints/README.es.md)

## `default-argument-omission`

Dada def power(base, exponent=2): seguida de un cuerpo válido, power(4) vincula exponent a 2 cuando se omite el segundo argumento.

**Respuesta:** verdadero

**Por qué:** El valor predeterminado almacenado proporciona exponent ausente; un argumento explícito podría reemplazarlo.

**Lección:** [Valores Predeterminados](../../../functions/06-default-values/README.es.md)

## `mutable-default-reuse`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
def add(value, values=[]):
    values.append(value)
    return values

print(add(1))
print(add(8, []))
print(add(3))
```

**Respuesta, la salida exacta:**

```text
[1]
[8]
[1, 3]
```

**Por qué:** El argumento omitido reutiliza una lista predeterminada. La lista vacía explícita es separada, así que su 8 no afecta al valor predeterminado; la lista final predeterminada es \[1, 3\].

**Lección:** [Valores Predeterminados](../../../functions/06-default-values/README.es.md)

## `variadic-collection-shapes`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
def inspect(first, *extras, **options):
    print(first)
    print(extras)
    print(options["mode"])

inspect(5, 6, 7, mode="fast")
```

**Respuesta, la salida exacta:**

```text
5
(6, 7)
fast
```

**Por qué:** El primer parámetro obligatorio recibe 5. Los argumentos posicionales extra forman la tupla (6, 7); el argumento nombrado extra forma un diccionario que contiene mode.

**Lección:** [*args y **kwargs](../../../functions/07-args-and-kwargs/README.es.md)

## `function-result-pipeline`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
def double(value):
    return value * 2

def add_one(value):
    return value + 1

middle = double(3)
final = add_one(middle)
print(middle, final)
```

**Respuesta, la salida exacta:**

```text
6 7
```

**Por qué:** double(3) produce 6; add\_one recibe 6 y devuelve 7. El valor intermedio sigue siendo 6.

**Lección:** [Funciones Trabajando Juntas](../../../functions/08-functions-working-together/README.es.md)

## `discarded-return-does-not-rebind`

Si increase(n) solo devuelve n + 1 y no modifica estado, llamar a increase(score) sin asignar su resultado cambia el entero score de quien llama.

**Respuesta:** falso

**Por qué:** El entero devuelto se descarta; haría falta asignación para revincular el nombre de quien llama.

**Lección:** [Flujo de Datos Entre Funciones](../../../functions/09-data-flow-between-functions/README.es.md)

## `parameter-rebind-versus-mutation`

Predice la salida estándar exacta, incluido el salto de línea final. Los finales de línea se normalizan a LF.

```python
def change(items):
    items.append(2)
    items = [9]
    return items

original = [1]
result = change(original)
print(original)
print(result)
```

**Respuesta, la salida exacta:**

```text
[1, 2]
[9]
```

**Por qué:** La primera llamada modifica la lista compartida al añadir 2. Reasignar el parámetro local a \[9\] no cambia la vinculación de quien llama. La lista devuelta es separada.

**Lección:** [Flujo de Datos Entre Funciones](../../../functions/09-data-flow-between-functions/README.es.md)
