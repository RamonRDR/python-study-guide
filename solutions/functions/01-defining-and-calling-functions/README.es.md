# Definir y Llamar Funciones: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../functions/01-defining-and-calling-functions/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_banner.py](study_banner.py).

```python
def show_study_banner():
    print("==========")
    print("STUDY TIME")
    print("==========")


print("Before")
show_study_banner()
print("After")
show_study_banner()
```

### Salida

```text
Before
==========
STUDY TIME
==========
After
==========
STUDY TIME
==========
```

## Respuestas

1. La línea `def show_study_banner():` y sus tres líneas con sangría.
2. Las dos líneas `show_study_banner()`, con paréntesis y sin sangría.
3. Una vez.
4. Dos veces.
5. Porque cada llamada ejecuta todo el cuerpo otra vez.
6. Solo aparecen `Before` y `After`. Python todavía crea la función, pero nadie ejecuta su cuerpo.
7. No se ejecuta nada y no hay error: el nombre solo se refiere a la función.
8. La instrucción `def`, las dos llamadas a `print()` fuera de la función y las dos llamadas a la función.
9. Las tres llamadas a `print()` con sangría.
