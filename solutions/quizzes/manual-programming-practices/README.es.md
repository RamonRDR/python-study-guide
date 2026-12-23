# Práctica manual e ingeniería de software: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `predict-before-execution`

Anotar una entrada pequeña y salida esperada a mano antes de ejecutar ayuda a revelar malentendidos.

**Respuesta:** verdadero

**Por qué:** Una predicción explícita aporta evidencia para comparar con el resultado obtenido.

**Lección:** [Programación manual y depuración](../../../manual-programming-practices/01-manual-coding-and-debugging/README.es.md)

## `traceback-diagnosis-first`

Una función falla en runtime con traceback. ¿Qué enfoque diagnóstico inicial corresponde a la lección?

- Capturar todas las excepciones e ignorarlas.
- Reescribir inmediatamente todo el programa.
- Leer la excepción final e inspeccionar el frame pertinente.
- Cambiar varias líneas al azar.

**Respuesta:** Leer la excepción final e inspeccionar el frame pertinente.

**Por qué:** Lee tipo y mensaje de excepción, identifica el frame pertinente y después inspecciona valores y tipos.

**Lección:** [Programación manual y depuración](../../../manual-programming-practices/01-manual-coding-and-debugging/README.es.md)

## `acceptance-observable-evidence`

Los criterios de aceptación conectan requisitos con comportamiento esperado observable.

**Respuesta:** verdadero

**Por qué:** Los criterios de aceptación convierten requisitos en resultados verificables.

**Lección:** [Desarrollo guiado por especificaciones](../../../manual-programming-practices/02-specification-driven-development/README.es.md)

## `sdd-exact-int-contract`

El ejercicio de progreso de lectura acepta solo valores del tipo int incorporado exacto. ¿Qué debe hacer remaining\_pages(True, 0)?

- Devolver 1
- ValueError
- Devolver 0
- TypeError

**Respuesta:** TypeError

**Por qué:** True es bool, no int exacto. El ejercicio lo rechaza deliberadamente con TypeError.

**Lección:** [Desarrollo guiado por especificaciones](../../../manual-programming-practices/02-specification-driven-development/README.es.md)

## `sdd-type-before-range`

Según el contrato documentado de progreso de lectura, total\_pages es -3 y pages\_read es "7". ¿Qué fallo tiene precedencia?

- TypeError
- ValueError
- IndexError
- Ninguna excepción

**Respuesta:** TypeError

**Por qué:** El contrato comprueba tipos exactos antes de rangos, por lo que el argumento cadena causa TypeError pese al total negativo.

**Lección:** [Desarrollo guiado por especificaciones](../../../manual-programming-practices/02-specification-driven-development/README.es.md)

## `tdd-red-first`

En Red, una prueba de comportamiento ausente debe ejecutarse antes de implementarlo.

**Respuesta:** verdadero

**Por qué:** Observar el fallo previsto demuestra que la prueba detecta comportamiento ausente.

**Lección:** [Desarrollo guiado por pruebas](../../../manual-programming-practices/03-test-driven-development/README.es.md)

## `tdd-refactor-preserve-behavior`

Todas las pruebas especificadas pasan. Quieres eliminar código duplicado sin cambiar comportamiento. ¿Qué debes hacer?

- Refactorizar y omitir pruebas.
- Refactorizar en pasos pequeños y volver a ejecutar la suite.
- Eliminar pruebas que fallen tras el cambio.
- Cambiar salidas especificadas sin aprobación.

**Respuesta:** Refactorizar en pasos pequeños y volver a ejecutar la suite.

**Por qué:** Refactoriza la estructura y vuelve a ejecutar la suite para comprobar que el comportamiento especificado permanece igual.

**Lección:** [Desarrollo guiado por pruebas](../../../manual-programming-practices/03-test-driven-development/README.es.md)

## `green-ci-not-complete-proof`

Un CI aprobado demuestra que todo requisito es correcto, por lo que code review y evidencia de aceptación son innecesarios.

**Respuesta:** falso

**Por qué:** CI ejecuta comprobaciones configuradas; la revisión todavía compara el cambio con requisitos, riesgos, límites y evidencia.

**Lección:** [Flujo profesional de Python](../../../manual-programming-practices/04-professional-workflow/README.es.md)
