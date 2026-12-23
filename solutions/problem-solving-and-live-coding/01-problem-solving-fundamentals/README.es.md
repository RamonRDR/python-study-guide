# Fundamentos de resolución de problemas: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../problem-solving-and-live-coding/01-problem-solving-fundamentals/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [qualifying_days.py](qualifying_days.py).

```python
def count_qualifying_days(minutes_by_day: list[int], goal: int = 20) -> int:
    days = 0
    for minutes in minutes_by_day:
        if minutes >= goal:
            days += 1
    return days


cases = [
    ([12, 20, 25], 2),
    ([20, 5, 20, 19], 2),
    ([], 0),
    ([1, 2], 0),
]
for minutes_by_day, expected in cases:
    result = count_qualifying_days(minutes_by_day)
    print(minutes_by_day, result, result == expected)
```

### Salida

```text
[12, 20, 25] 2 True
[20, 5, 20, 19] 2 True
[] 0 True
[1, 2] 0 True
```

## Ejemplos y plan

- `[12, 20, 25]` con el objetivo 20: 20 y 25 cumplen, así que la respuesta es 2.
- `[20, 5, 20, 19]`: los dos valores 20 cumplen, y 19 no. La respuesta es 2.
- Pseudocódigo: empieza el recuento en cero; para cada valor, si es al menos el objetivo, suma uno; devuelve el recuento.

## Por qué funciona

- El filtro es el mismo en los dos contratos. Lo que cambia es la unidad de la respuesta: `total += minutes` suma minutos y da 45, y `days += 1` cuenta días y da 2.
- El valor 20 prueba el límite, y 19 está justo por debajo. La lista vacía da cero sin un caso especial.
