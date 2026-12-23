# Entender las entrevistas técnicas: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../technical-interview-preparation/01-understanding-technical-interviews/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

Este ejercicio no tiene una única respuesta correcta. Usa el ejemplo y la lista para evaluar la tuya.

## Un ejemplo

- **Problema y entrada:** "Mi programa recibe una lista con los minutos estudiados cada día y un objetivo."
- **Decisión y resultado:** "Usé un bucle con un contador, porque basta una pasada. Devuelve cuántos días alcanzaron el objetivo."
- **Prueba y limitación:** "Lo ejecuté con un valor igual al objetivo, y se cuenta. No probé valores negativos: el contrato dice que no ocurren."
- **Cambio de requisito:** "Ahora devuelve la secuencia de días más larga." El filtro se mantiene, pero el contador vuelve a cero en cada día por debajo del objetivo, y otra variable guarda el valor mayor. Las pruebas necesitan días seguidos y días separados.

## Cómo evaluar tu respuesta

- Dura dos minutos o menos, y una persona que nunca vio el código entiende el resultado.
- "Ejecuté" y "vi" describen evidencia. "Creo" y "debería" describen una suposición. Cambia cualquier frase que mezcle las dos.
- Dijiste el efecto del cambio en el contrato, el código y las pruebas, y no solo en el código.
