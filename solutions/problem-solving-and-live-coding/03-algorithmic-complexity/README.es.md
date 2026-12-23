# Complejidad algorítmica: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../problem-solving-and-live-coding/03-algorithmic-complexity/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [growth.py](growth.py).

```python
def count_matches(values: list[int], target: int) -> int:
    count = 0
    for value in values:
        if value == target:
            count += 1
    return count


def list_matches(values: list[int], target: int) -> list[int]:
    return [value for value in values if value == target]


for size in (4, 8, 16):
    scan = sum(1 for _ in range(size))
    two_scans = scan + sum(1 for _ in range(size))
    pairs = sum(1 for _ in range(size) for _ in range(size))
    halvings, remaining = 0, size
    while remaining > 1:
        remaining //= 2
        halvings += 1
    print(f"n={size}: scan {scan}, two scans {two_scans}, pairs {pairs}, halvings {halvings}")

same = [7] * 8
print(count_matches(same, 7), list_matches(same, 7))
```

### Salida

```text
n=4: scan 4, two scans 8, pairs 16, halvings 2
n=8: scan 8, two scans 16, pairs 64, halvings 3
n=16: scan 16, two scans 32, pairs 256, halvings 4
8 [7, 7, 7, 7, 7, 7, 7, 7]
```

## Por qué funciona

- De n = 4 a n = 8, el recorrido se duplica, los pares se hacen cuatro veces mayores y la división por la mitad gana un paso.
- Dos recorridos independientes hacen 2n visitas. Cuando n se duplica, 2n también solo se duplica. La constante 2 no cambia la forma del crecimiento, así que la clase es O(n). Los pares son O(n²) porque un bucle se ejecuta entero dentro del otro.
- Las dos funciones visitan n valores. `count_matches()` guarda un número: O(1) de espacio auxiliar y de salida. `list_matches()` puede devolver n valores, como en el ejemplo: la salida es O(n), y el espacio auxiliar, sin la salida, sigue siendo O(1). Di cuál de los dos estás contando.
