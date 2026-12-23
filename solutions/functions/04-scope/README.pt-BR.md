# Escopo: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../functions/04-scope/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [trace_scope.py](trace_scope.py).

```python
language = "Python"


def describe_topic(topic):
    label = f"{language}: {topic}"
    return label


result = describe_topic("scope")
print(result)
```

### Saída

```text
Python: scope
```

## Respostas

1. `language`, `describe_topic` e `result`.
2. `topic`, que é um parâmetro, e `label`.
3. Porque ela só lê o nome. O Python não encontra `language` entre os nomes locais e continua a busca no módulo.
4. `return` entrega o valor a quem chama, que o guarda em `result`. O nome `label` só existe durante a chamada: `print(label)` fora dela gera `NameError`.
5. Uma atribuição torna `language` local na função inteira. Se ela vem antes da f-string, a função usa o valor local e o módulo mantém `"Python"`. Se vem depois, ler o nome primeiro gera `UnboundLocalError`.
