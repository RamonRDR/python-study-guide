# Tuplas e Inmutabilidad: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../collections/03-tuples-and-immutability/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [tuple_practice.py](tuple_practice.py).

```python
learning_record = ("collections", "tuples", 60, True)

print("Record:", learning_record)
print("Length:", len(learning_record))
print("First:", learning_record[0])
print("Last:", learning_record[-1])
print("Middle:", learning_record[1:3])
print("Contains tuples:", "tuples" in learning_record)

phase, topic, minutes, completed = learning_record
print("Phase:", phase)
print("Topic:", topic)
print("Minutes:", minutes)
print("Completed:", completed)

next_topic = ("dictionaries",)
print("Next:", next_topic)
print("Next type:", type(next_topic))

extended_record = learning_record + next_topic
print("Extended:", extended_record)
print("Original:", learning_record)
```

### Salida

```text
Record: ('collections', 'tuples', 60, True)
Length: 4
First: collections
Last: True
Middle: ('tuples', 60)
Contains tuples: True
Phase: collections
Topic: tuples
Minutes: 60
Completed: True
Next: ('dictionaries',)
Next type: <class 'tuple'>
Extended: ('collections', 'tuples', 60, True, 'dictionaries')
Original: ('collections', 'tuples', 60, True)
```

## Por qué funciona

- El desempaquetado necesita un nombre para cada elemento. Con tres nombres, Python lanza `ValueError`.
- La coma crea la tupla de un elemento. `("dictionaries")` es solo un texto entre paréntesis.
- `+` crea una tupla nueva. La original no puede cambiar.
