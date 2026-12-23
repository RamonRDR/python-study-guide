# Valores de Retorno: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../functions/03-return-values/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [temperature_category.py](temperature_category.py).

```python
def classify_temperature(temperature):
    if temperature >= 30:
        return "hot"
    if temperature >= 18:
        return "mild"
    return "cold"


first_category = classify_temperature(34)
second_category = classify_temperature(22)
third_category = classify_temperature(10)

print(first_category)
print(second_category)
print(third_category)
```

### Salida

```text
hot
mild
cold
```

## Por qué funciona

- `return` termina la función, así que el segundo `if` solo se ejecuta para valores inferiores a 30. No necesita repetir `temperature < 30`.
- El orden importa. Con la prueba de 18 primero, el valor 34 se clasificaría como mild.
- La función devuelve y no imprime. Quien llama guarda cada resultado y decide qué hacer con él.
- Prueba también los límites: 30 es hot, 18 es mild y 17.9 es cold.
