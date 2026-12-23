# Resolución de problemas y live coding: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `qualifying-minute-sum`

Para tiempos \[19, 20, 21, 2\], suma los minutos de los días que alcanzan la meta de 20 minutos.

- 2
- 41
- 62
- 20

**Respuesta:** 41

**Por qué:** 20 y 21 cumplen; su suma es 41.

**Lección:** [Fundamentos de resolución de problemas](../../../problem-solving-and-live-coding/01-problem-solving-fundamentals/README.es.md)

## `capacity-inclusive-boundary`

Con enteros válidos, un grupo igual a la capacidad debe rechazarse.

**Respuesta:** falso

**Por qué:** La capacidad es inclusiva; se acepta un grupo que la llena.

**Lección:** [Restricciones y casos límite](../../../problem-solving-and-live-coding/02-constraints-and-edge-cases/README.es.md)

## `big-o-not-seconds`

Una cota O(n) especifica los segundos exactos para cada tamaño de entrada.

**Respuesta:** falso

**Por qué:** Big O describe crecimiento asintótico, no segundos transcurridos.

**Lección:** [Complejidad algorítmica](../../../problem-solving-and-live-coding/03-algorithmic-complexity/README.es.md)

## `repeated-lookup-tradeoff`

Muchas consultas de pertenencia reutilizan una colección de n elementos hashables distintos de tamaño acotado. ¿Qué compromiso es adecuado?

- Un set no requiere espacio adicional.
- Un set garantiza consulta constante en el peor caso.
- Intercambiar espacio y coste inicial por consulta esperada más rápida.

**Respuesta:** Intercambiar espacio y coste inicial por consulta esperada más rápida.

**Por qué:** Un set hash usa O(n) de espacio auxiliar y consulta O(1) esperada bajo supuestos normales de hashing; construirlo tiene coste.

**Lección:** [Complejidad algorítmica](../../../problem-solving-and-live-coding/03-algorithmic-complexity/README.es.md)

## `recursive-sum-trace`

Predice la salida impresa exacta, incluido el salto de línea final.

```python
def total(n):
    if n == 0:
        return 0
    return n + total(n - 1)

print(total(4))
```

**Respuesta, la salida exacta:**

```text
10
```

**Por qué:** El caso base devuelve cero; al retornar las llamadas se suman 1, 2, 3 y 4, dando 10.

**Lección:** [Recursividad](../../../problem-solving-and-live-coding/04-recursion/README.es.md)

## `binary-first-match-boundary`

En búsqueda binaria semiabierta del primer índice con valor al menos objetivo, values\[mid\] == target. ¿Cómo cambiar el intervalo?

- left = mid + 1
- right = mid
- return mid

**Respuesta:** right = mid

**Por qué:** Define right = mid; puede existir un valor igual anterior, conservando el invariante de límite inferior.

**Lección:** [Algoritmos de búsqueda](../../../problem-solving-and-live-coding/05-searching-algorithms/README.es.md)

## `insertion-stable-shift`

Para mantener insertion sort estable con registros de claves iguales, ¿qué registros anteriores deben desplazarse?

- >=
- \<
- >
- ==

**Respuesta:** >

**Por qué:** Desplaza claves estrictamente mayores, no iguales, conservando orden relativo original.

**Lección:** [Algoritmos de ordenación](../../../problem-solving-and-live-coding/06-sorting-algorithms/README.es.md)

## `rolling-window-update`

Una ventana fija avanza una posición a la derecha. ¿Qué actualización evita sumar toda la ventana otra vez?

- total + outgoing + incoming
- total - outgoing - incoming
- total - outgoing + incoming

**Respuesta:** total - outgoing + incoming

**Por qué:** Resta el valor saliente y suma el entrante; la ventana conserva su tamaño.

**Lección:** [Patrones de resolución de problemas](../../../problem-solving-and-live-coding/07-problem-solving-patterns/README.es.md)

## `distinct-window-monotonic`

En Mayor Subcadena sin Repetición, left es 2 y el carácter actual apareció por última vez en índice 0. ¿Qué nuevo límite mantiene el invariante?

- 1
- 0
- 2
- 3

**Respuesta:** 2

**Por qué:** Usa max(left, previous + 1), obteniendo 2. Una aparición fuera de la ventana no debe mover left hacia atrás.

**Lección:** [Retos de cadenas y números](../../../problem-solving-and-live-coding/08-strings-and-numbers/README.es.md)

## `flatten-shared-accumulator`

Para Aplanar Listas Anidadas, ¿qué diseño recursivo evita copias repetidas conservando duplicados y orden en profundidad?

- Recoge hojas en un set.
- Pasa una lista de salida por las llamadas recursivas.
- Ordena todas las hojas tras recorrer.

**Respuesta:** Pasa una lista de salida por las llamadas recursivas.

**Por qué:** Usa una lista nueva de resultado; visita listas internas inmediatamente y añade cada hoja una vez.

**Lección:** [Retos de funciones y recursividad](../../../problem-solving-and-live-coding/10-functions-and-recursion/README.es.md)

## `binary-target-exclusive-end`

En Rango Binario del Objetivo, el primer valor >= objetivo está en índice 2 y es igual al objetivo. El primero > objetivo está en índice 6. ¿Qué par inclusivo se devuelve?

- \[2, 6\]
- \[2, 5\]
- \[-1, -1\]
- \[3, 5\]

**Respuesta:** \[2, 5\]

**Por qué:** El límite superior es exclusivo; resta uno, obteniendo \[2, 5\].

**Lección:** [Retos de búsqueda y ordenación](../../../problem-solving-and-live-coding/11-searching-and-sorting/README.es.md)

## `pair-duplicate-multiplicity`

En Multiplicidad de Pares Ordenados, ¿cuántos pares de índices i \< j en \[1, 1, 1, 4, 4\] suman 5?

- 1
- 2
- 5
- 6

**Respuesta:** 6

**Por qué:** Hay tres posiciones con 1 y dos con 4; 3 \* 2 = 6 pares de índices distintos.

**Lección:** [Retos de algoritmos y complejidad](../../../problem-solving-and-live-coding/12-algorithms-and-complexity/README.es.md)

## `negative-window-initialization`

En Depurar Ventana Negativa, best comienza en max(0, total). ¿Qué cambio corrige ventanas solo negativas sin alterar la actualización móvil?

- best = 0
- best = total
- best = abs(total)

**Respuesta:** best = total

**Por qué:** Inicializa best = total tras calcular la primera ventana real, pues cero puede no ser suma válida.

**Lección:** [Retos de depuración](../../../problem-solving-and-live-coding/13-debugging-challenges/README.es.md)

## `inventory-order-and-delta`

Conciliación de Inventario recibe expected \[\["b",2\],\["a",1\],\["b",3\]\] y actual \[\["a",1\],\["c",2\],\["b",4\]\]. ¿Qué salida sigue el contrato?

- \[\["b",5,4,1\],\["c",0,2,-2\]\]
- \[\["c",0,2,2\],\["b",5,4,-1\]\]
- \[\["b",5,4,-1\],\["c",0,2,2\]\]

**Respuesta:** \[\["b",5,4,-1\],\["c",0,2,2\]\]

**Por qué:** Agrega b a esperado 5 y real 4, delta -1; a es igual y se omite; c solo está en actual con delta 2. Conserva el orden de expected primero.

**Lección:** [Retos mixtos](../../../problem-solving-and-live-coding/15-mixed-challenges/README.es.md)
