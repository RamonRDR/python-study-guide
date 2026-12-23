# Tuplas e Imutabilidade: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../collections/03-tuples-and-immutability/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [tuple_practice.py](tuple_practice.py).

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

### Saída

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

## Por que funciona

- O desempacotamento precisa de um nome para cada item. Com três nomes, o Python lança `ValueError`.
- A vírgula cria a tupla de um item. `("dictionaries")` é só um texto entre parênteses.
- `+` cria uma nova tupla. A original não pode mudar.
