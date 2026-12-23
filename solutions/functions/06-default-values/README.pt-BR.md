# Valores Padrão: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../functions/06-default-values/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [reminder.py](reminder.py).

```python
def build_reminder(task: str, priority: str = "normal", done: bool = False) -> str:
    status = "done" if done else "pending"
    return f"{task} | priority: {priority} | {status}"


def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


print(build_reminder("Study Python"))
print(build_reminder("Review functions", priority="high"))

first_tags = add_tag("python")
second_tags = add_tag("functions")
print(first_tags)
print(second_tags)
```

### Saída

```text
Study Python | priority: normal | pending
Review functions | priority: high | pending
['python']
['functions']
```

## Por que funciona

- As duas listas são separadas porque `tags = []` é executado no corpo, uma vez para cada chamada sem lista.
- A verificação é `is None` e não `if not tags`: uma lista vazia enviada por quem chama deve ser usada, não trocada.

## Respostas

1. O parâmetro `language` é opcional, e `"English"` é o valor dele quando a chamada não envia um.
2. Quando a chamada não envia um argumento para aquele parâmetro.
3. O valor enviado é usado, mesmo que seja `None`, `0` ou um texto vazio.
4. Os argumentos posicionais preenchem os parâmetros da esquerda para a direita. Um parâmetro posicional obrigatório depois de um opcional é um `SyntaxError`.
5. Uma vez, quando o Python executa a instrução `def`, e não em cada chamada.
6. Todas as chamadas usam a única lista criada com a função, então os itens se acumulam.
7. `None` nunca muda, e o corpo cria uma nova lista em cada chamada que precisa de uma.
8. Não. Ele só preenche um argumento ausente. Um valor errado é aceito, a menos que o corpo o confira.
9. A anotação diz a pessoas e ferramentas qual tipo é esperado. O padrão dá um valor e torna o argumento opcional.
10. Um padrão esconde uma decisão. Se o valor é importante, como um valor a pagar, quem chama precisa escolhê-lo.
