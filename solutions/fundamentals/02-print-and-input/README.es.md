# Salida con `print()` y Entrada con `input()`: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../fundamentals/02-print-and-input/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [learning_check_in.py](learning_check_in.py).

```python
learner_name = input("What is your name? ")
study_topic = input("Which Python topic do you want to study? ")
practice_minutes = input("How many minutes do you plan to practice? ")

print()
print("LEARNING CHECK-IN")
print("Name:", learner_name)
print("Topic:", study_topic)
print("Minutes:", practice_minutes)
print("Study", "Understand", "Practice", sep=" -> ")
print("Starting", end="...")
print("Ready!")
```

### Ejemplo de ejecución

El texto después de cada pregunta lo escribió el usuario.

```text
What is your name? Maya
Which Python topic do you want to study? print()
How many minutes do you plan to practice? 30

LEARNING CHECK-IN
Name: Maya
Topic: print()
Minutes: 30
Study -> Understand -> Practice
Starting...Ready!
```

## Por qué funciona

- `input()` muestra la pregunta, espera y devuelve el texto escrito. Las tres respuestas se guardan en variables porque se usan después.
- `practice_minutes` es texto, aunque el usuario escriba solo números. Eso basta aquí, porque el programa solo lo muestra.
- `print()` sin argumentos imprime solo el fin de una línea, y así crea la línea en blanco.
- `sep=" -> "` va entre los valores. `end="..."` sustituye el salto de línea, así que `Ready!` continúa en la misma línea.
