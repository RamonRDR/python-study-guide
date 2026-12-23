# Proyectos Prácticos: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `expense-reject-zero`

Según el contrato del expense tracker, un importe de cero es válido.

**Respuesta:** falso

**Por qué:** Los importes deben ser positivos; cero se rechaza sin añadir un registro parcial.

**Lección:** [Control de Gastos](../../../practical-projects/01-expense-tracker/README.es.md)

## `grade-weight-atomic-rejection`

Las evaluaciones ya suman un 80% de peso. Se envía una evaluación individual válida con peso del 30%. ¿Qué debe ocurrir?

- Añadir e informar 110%.
- Reducir silenciosamente el nuevo peso al 20%.
- Rechazar y mantener la colección intacta.
- Borrar todas las evaluaciones anteriores.

**Respuesta:** Rechazar y mantener la colección intacta.

**Por qué:** La suma futura supera el 100%; rechaza antes de añadir, conservando intacta la colección anterior.

**Lección:** [Calculadora de Notas](../../../practical-projects/02-grade-calculator/README.es.md)

## `registration-canonical-uniqueness`

Un username normalizado es estructuralmente válido, pero ya pertenece a otro usuario registrado. ¿Qué debe hacer el registro?

- Rechazar el duplicado.
- Aceptar porque la sintaxis es válida.
- Reemplazar la cuenta original.
- Añadir un sufijo aleatorio sin preguntar.

**Respuesta:** Rechazar el duplicado.

**Por qué:** La validez estructural es distinta de la disponibilidad. Rechaza el username canónico duplicado.

**Lección:** [Registro de Usuarios](../../../practical-projects/03-user-registration/README.es.md)

## `csv-row-rejection-isolated`

Un CSV tiene encabezado correcto y comillas válidas, pero una fila tiene duración negativa. ¿Cómo lo maneja el analizador?

- Rechazar todo el documento como error de schema.
- Establecer duración cero silenciosamente.
- Aceptar la duración negativa.
- Rechazar esa fila y conservar las válidas.

**Respuesta:** Rechazar esa fila y conservar las válidas.

**Por qué:** Una duración negativa viola la regla de fila: registra RejectedRow y conserva las demás filas válidas.

**Lección:** [Analizador CSV](../../../practical-projects/04-csv-analyzer/README.es.md)

## `report-inclusive-boundaries`

Los registros en las fechas inicial y final se incluyen en la ventana de este proyecto.

**Respuesta:** verdadero

**Por qué:** La ventana incluye ambos límites; fechas iguales forman una ventana válida de un día.

**Lección:** [Generador de Informes](../../../practical-projects/05-report-generator/README.es.md)

## `organizer-exact-name-atomic-boundary`

En un filesystem Linux case-sensitive, el organizador realiza el último escaneo de colisiones casefold. Un proceso externo no cooperativo crea un nombre equivalente con distinta caja justo antes del commit atómico. ¿Qué garantía se documenta?

- Se garantiza unicidad case-insensitive atómica.
- Solo no-replace del nombre exacto es atómico; la unicidad lógica casefold no se garantiza ante esa carrera.
- La operación atómica siempre sobrescribe el nombre exacto existente.
- Windows y Linux ofrecen garantías idénticas con descriptores fijados.

**Respuesta:** Solo no-replace del nombre exacto es atómico; la unicidad lógica casefold no se garantiza ante esa carrera.

**Por qué:** RENAME\_NOREPLACE protege atómicamente el nombre exacto de destino, no todos los nombres equivalentes por casefold en un filesystem case-sensitive.

**Lección:** [Organizador de Archivos](../../../practical-projects/06-file-organizer/README.es.md)

## `reconciliation-duplicate-source`

Dos registros de la misma fuente tienen la misma referencia normalizada. ¿Qué comportamiento exige el contrato de conciliación?

- Conservar el primero.
- Conservar el último.
- Sumar ambos importes.
- Lanzar ValueError.

**Respuesta:** Lanzar ValueError.

**Por qué:** Las referencias duplicadas hacen ambigua la entrada; rechaza con ValueError en vez de elegir un registro silenciosamente.

**Lección:** [Flujo Ficticio de Conciliación](../../../practical-projects/07-fictional-reconciliation-workflow/README.es.md)

## `automation-failure-publication`

Una solicitud válida tiene éxito en prepare y process, luego falla en verify. ¿Qué debe conservar y publicar su resultado?

- Publicar salida parcial y marcar éxito.
- Descartar toda la evidencia previa.
- Conservar evidencia previa, omitir finalize, marcar fallo y no publicar salida.
- Ejecutar finalize como si verify hubiera tenido éxito.

**Respuesta:** Conservar evidencia previa, omitir finalize, marcar fallo y no publicar salida.

**Por qué:** La ejecución falla; finalize se omite, la evidencia exitosa previa se conserva y no se publica salida, porque se exige éxito completo.

**Lección:** [Flujo Simulado de Automatización](../../../practical-projects/08-simulated-automation-flow/README.es.md)
