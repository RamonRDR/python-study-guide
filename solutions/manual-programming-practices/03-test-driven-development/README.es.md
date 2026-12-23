# Desarrollo guiado por pruebas: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../manual-programming-practices/03-test-driven-development/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

El código completo está en la lección: [implementación](../../../manual-programming-practices/03-test-driven-development/examples/reading_progress.py) y [pruebas](../../../manual-programming-practices/03-test-driven-development/examples/test_reading_progress.py). Esta página tiene el ciclo que debes anotar y las respuestas.

## Un ejemplo del registro

1. **Rojo:** `(20, 7)` se detiene con `NotImplementedError`. **Verde:** `return total_pages - pages_read`.
2. **Ya verde:** `(20, 0)`, `(20, 20)` y `(0, 0)` pasan sin cambios. Se quedan como protección.
3. **Rojo:** `(20, 21)` devuelve -1 y no aparece ninguna excepción. **Verde:** la comprobación del rango con `ValueError`.
4. **Rojo:** `(True, 0)` devuelve 1. **Verde:** la comprobación del tipo exacto, antes de la comprobación del rango.
5. **Refactorización:** agrupa los casos de límite con `subTest()` y ejecuta todo de nuevo.

## Qué hace fallar cada defecto

- **`+` en lugar de `-`:** `test_normal`, `test_boundaries` y `test_no_terminal_output`, que también comprueba el resultado.
- **Sin la comprobación de tipo:** `test_invalid_types`, `test_type_error_precedes_value_error` y `test_reject_int_subclass`.
- **Sin la comprobación del rango:** solo `test_invalid_ranges`.

## Respuestas

1. Las pruebas comprueban los ejemplos que alguien eligió. Una entrada en la que nadie pensó todavía puede fallar, el propio requisito puede estar mal, y un código confuso puede pasar todo. Por eso la revisión y la especificación siguen siendo necesarias.
