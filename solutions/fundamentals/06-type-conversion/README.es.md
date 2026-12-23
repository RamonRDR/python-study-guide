# Conversión de Tipos: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../fundamentals/06-type-conversion/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [order_total.py](order_total.py).

```python
quantity = int(input("Quantity: "))
price = float(input("Price: "))

total = quantity * price
print("Total:", total)
```

### Ejemplo de ejecución

El texto después de cada pregunta lo escribió el usuario.

```text
Quantity: 3
Price: 2.5
Total: 7.5
```

## Texto incompatible

- Con `three` como cantidad, el programa se detiene en la primera línea con `ValueError: invalid literal for int() with base 10: 'three'`.
- Con `2.5` como cantidad también hay un `ValueError`: `int()` no acepta un texto con parte decimal.
- Con `2,5` como precio, `float()` también falla, porque Python espera un punto.

## Por qué funciona

- `input()` siempre devuelve texto, así que cada respuesta se convierte antes del cálculo.
- La cantidad es un conteo, así que usa `int()`. El precio puede tener parte decimal, así que usa `float()`.
- Un `int` multiplicado por un `float` da un `float`. Para dinero real, un capítulo posterior muestra `Decimal`.
