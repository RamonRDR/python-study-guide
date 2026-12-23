# Parámetros y Argumentos: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../functions/02-parameters-and-arguments/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [study_card.py](study_card.py).

```python
def show_study_card(topic, minutes):
    print("Topic:", topic)
    print("Minutes:", minutes)


show_study_card("Python", 45)
show_study_card(topic="SQL", minutes=30)
```

### Salida

```text
Topic: Python
Minutes: 45
Topic: SQL
Minutes: 30
```

## Respuestas

1. `name`.
2. `"Maya"`.
3. Sí. Cada llamada asocia el parámetro de nuevo, como muestra `topic` en el ejercicio.
4. El orden: el primer argumento va al primer parámetro, el segundo al segundo.
5. Muestran el significado de cada valor en la llamada, y el orden deja de importar.
6. No. `show_study_card(topic="SQL", 30)` es un `SyntaxError`.
7. Python lanza `TypeError` y nombra el argumento que falta. El cuerpo no se ejecuta.
8. Python lanza `TypeError`, por ejemplo en `show_study_card("SQL", topic="Python")`: varios valores para el argumento `topic`.
9. No. Se pasa el valor, no el nombre de la variable.
10. Sí, cualquier objeto puede ser un argumento. La función recibe la misma lista, así que un cambio dentro de ella se ve fuera.
