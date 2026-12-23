# Revisão dos fundamentos de Python: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/03-python-fundamentals-review/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [tags.py](tags.py).

```python
def add_tag(tags: list[str], tag: str) -> list[str]:
    return [*tags, tag]


original = ["python"]
result = add_tag(original, "testing")
print(original, result)
print(add_tag([], "testing"))
print(add_tag(["python"], "python"))
```

### Saída

```text
['python'] ['python', 'testing']
['testing']
['python', 'python']
```

## Por que funciona

- **Previsão para o original:** `['python', 'testing']` duas vezes. `append()` muda a única lista que existe, e os dois nomes se referem a ela.
- `[*tags, tag]` cria outra lista, então `original` continua com um item.
- Este contrato permite duplicados, como a última linha mostra. Para recusá-los, devolva `tags.copy()` quando `tag in tags`, e escreva a regra na documentação.

## Respostas

1. **LEGB:** o Python procura um nome no escopo local, depois nas funções externas, no módulo e nos nomes embutidos. Para no primeiro que encontrar.
2. **Curto-circuito:** `a and b` não avalia `b` quando `a` é falso, e `a or b` não avalia quando `a` é verdadeiro. Por isso `values and values[0]` é seguro com uma lista vazia.
3. **Igualdade e identidade:** `==` compara valores, e `is` pergunta se os dois nomes se referem ao mesmo objeto. Duas listas iguais podem ser objetos diferentes.
4. **`is None`:** só existe um `None`, e uma classe pode definir o próprio `==`. `is` não pode ser personalizado, então a resposta está sempre certa.
