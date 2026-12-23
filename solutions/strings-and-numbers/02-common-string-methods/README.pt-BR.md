# Métodos Comuns de Strings: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../strings-and-numbers/02-common-string-methods/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [text_methods_practice.py](text_methods_practice.py).

```python
raw_text = "  Python,practice,python  "

print(f"Original: [{raw_text}]")

clean_text = raw_text.strip()
print("Clean:", clean_text)

lowercase_text = clean_text.lower()
print("Lowercase:", lowercase_text)
print("Python count:", lowercase_text.count("python"))

print("Replaced:", clean_text.replace(",", " | "))
print("Starts with Python:", clean_text.startswith("Python"))
print("Ends with python:", clean_text.endswith("python"))

parts = clean_text.split(",")
print("Parts:", parts)
print("Joined:", " -> ".join(parts))
```

### Saída

```text
Original: [  Python,practice,python  ]
Clean: Python,practice,python
Lowercase: python,practice,python
Python count: 2
Replaced: Python | practice | python
Starts with Python: True
Ends with python: True
Parts: ['Python', 'practice', 'python']
Joined: Python -> practice -> python
```

## Por que funciona

- Uma string nunca muda. Cada método devolve um novo texto, então os resultados usados de novo têm os próprios nomes.
- Os colchetes tornam visíveis os espaços externos. Sem eles, o texto original e o limpo parecem iguais.
- A contagem usa a versão em minúsculas. No texto limpo, `count("python")` acha só uma, porque `Python` tem letra maiúscula.
- `split()` pertence ao texto e `join()` pertence ao separador.
