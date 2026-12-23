# Recursividad: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../problem-solving-and-live-coding/04-recursion/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [countdown.py](countdown.py).

```python
def validate(number: int) -> None:
    if type(number) is not int:
        raise TypeError("number must be an integer")
    if not 0 <= number <= 100:
        raise ValueError("number must be from 0 to 100")


def _count_steps(number: int) -> int:
    if number == 0:
        return 0
    return 1 + _count_steps(number - 1)


def count_steps(number: int) -> int:
    validate(number)
    return _count_steps(number)


def count_steps_with_loop(number: int) -> int:
    validate(number)
    steps = 0
    while number > 0:
        number -= 1
        steps += 1
    return steps


for number in (0, 1, 4, 100):
    print(number, count_steps(number), count_steps_with_loop(number))

try:
    count_steps(-1)
except ValueError as error:
    print("Rejected:", error)
```

### Salida

```text
0 0 0
1 1 1
4 4 4
100 100 100
Rejected: number must be from 0 to 100
```

## Traza para n = 4

- Al bajar, las llamadas esperan: `4 + sum(3)`, `3 + sum(2)`, `2 + sum(1)`, `1 + sum(0)`.
- El caso base `sum(0)` devuelve 0 sin otra llamada. En ese momento, cinco llamadas están abiertas.
- Al volver, los valores son 0, 1, 3, 6 y 10.

## Por qué funciona

- Cada llamada recibe un entero una unidad menor. Un entero no negativo que siempre disminuye en uno debe llegar a 0, que es el caso base. Esta es la prueba del progreso.
- Con -1, los valores serían -2, -3 y así sucesivamente, alejándose de 0 hasta `RecursionError`. La comprobación lo impide antes de la primera llamada.
- Las dos versiones hacen n pasos. La recursiva mantiene n + 1 llamadas abiertas, O(n) de espacio, y el bucle mantiene dos números, O(1). Para este problema, prefiere el bucle.
