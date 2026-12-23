# Marcadores de Tarefas e Acompanhamento Técnico: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../comments-and-documentation/04-task-markers/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [rewritten_markers.py](rewritten_markers.py).

```python
def parse_code(raw_code: str) -> str:
    """Return a fictional product code without surrounding spaces."""
    # TODO(#128): Accept codes separated by semicolons after the import format
    # is approved. Remove this marker when the format test covers semicolons.

    # FIXME(#241): Codes such as "0042" lose their leading zeroes in the export.
    # Remove this marker when the export keeps the code as text.
    return raw_code.strip()


# NOTE: Rates are fractions: 0.15 means 15 percent.
SERVICE_RATE = 0.15


def calculate_service_fee(amount: float) -> float:
    """Return the fictional service fee for an amount."""
    # HACK(#305): The fictional provider sends negative amounts for refunds.
    # Remove abs() when the provider sends a separate refund field.
    return abs(amount) * SERVICE_RATE


print(parse_code(" 0042 "))
print(calculate_service_fee(-200.0))
```

### Saída

```text
0042
30.0
```

## Decisões sobre cada marcador

- `TODO: improve parser`: o rótulo está certo, mas "improve" não é uma ação. O texto novo diz o que aceitar, quando, e qual teste permite a remoção. Precisa de uma issue.
- `TODO(Ramon): fix leading zeroes later`: perder zeros é um defeito que já existe, então o rótulo é `FIXME`. Uma issue substitui o nome de uma pessoa, e "later" vira uma condição.
- `TODO: rates are fractions`: não há trabalho a fazer. É um fato que ajuda quem lê, então vira `NOTE`, sem issue e sem condição de remoção.
- `HACK: temporary workaround`: o rótulo pode estar certo, mas faltavam o motivo, a issue e o fim do "temporary".
- `XXX: check tenant isolation`: um cliente poderia ver os dados de outro. Isso não deve ficar como comentário: abra uma issue prioritária, escreva um teste e bloqueie a publicação até ele passar. Por isso não aparece no código acima.

## Procurar em um projeto

- `git grep -nE "TODO|FIXME|HACK|XXX|NOTE"` lista os marcadores com arquivo e linha. A resposta depende do seu projeto; uma boa revisão dá uma classe e um motivo a cada marcador.
- Ativo: a issue está aberta e a condição não aconteceu. Obsoleto: ninguém mais sabe o motivo, ou a issue não existe. Resolvido: a condição aconteceu, então apague o marcador. Desnecessário: repete o código ou descreve um desejo.
