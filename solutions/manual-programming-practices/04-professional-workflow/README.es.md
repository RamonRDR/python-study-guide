# Flujo profesional de Python: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../manual-programming-practices/04-professional-workflow/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Un ejemplo de la descripción del cambio

- **Título:** `feat: calculate remaining reading pages`.
- **Objetivo:** mostrar cuántas páginas faltan en un libro. Implementa R1 a R4 de `specification.md`.
- **Resumen:** una función pura que comprueba tipos, comprueba rangos y resta. El ADR explica por qué no pregunta ni imprime nada.
- **Evidencia:** el comando exacto y el resultado que viste, por ejemplo `python -m unittest discover -s . -p 'test_*.py' -v`, 7 pruebas, OK. AC1 a AC5 tienen una prueba.
- **Limitaciones:** solo un libro cada vez, y ejecutado solo en tu sistema. Si la CI no se ejecutó, escribe que no se ejecutó.
- **Fuera del alcance:** porcentajes, una base de datos y una interfaz.

## Qué debe encontrar la revisión

- Cada requisito tiene código y una prueba, y no hay código sin requisito.
- `git diff main...HEAD` muestra solo los archivos de este cambio, sin `.venv`, cachés, secretos ni datos personales.
- Los mensajes de las excepciones dicen qué se acepta, y los nombres coinciden con la especificación.

## Si hiciste la práctica opcional

- El pull request muestra una comprobación completada del workflow. Rompe una prueba a propósito, envíala y observa que la comprobación falla: esto demuestra que la CI ejecuta de verdad las pruebas. Después deshazlo con un nuevo commit.
- El merge ocurre después de la revisión y la aprobación, no inmediatamente después de la comprobación verde.
