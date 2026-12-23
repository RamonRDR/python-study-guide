# Funções: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `definition-body-delayed`

Executar uma instrução def para uma função comum com corpo simples não executa esse corpo; uma chamada posterior pode executá-lo.

**Resposta:** verdadeiro

**Por quê:** def cria e associa a função; o corpo executa quando ela é chamada.

**Aula:** [Definindo e Chamando Funções](../../../functions/01-defining-and-calling-functions/README.pt-BR.md)

## `missing-required-argument`

Qual categoria de erro ocorre quando este código chega a show\_city()?

```python
def show_city(city):
    print(city)

show_city()
```

- SyntaxError
- ValueError
- NameError
- TypeError

**Resposta:** TypeError

**Por quê:** TypeError ocorre porque o parâmetro obrigatório city não recebe um argumento. O corpo da função não é executado; uma chamada como show\_city("Lima") fornece o argumento ausente.

**Aula:** [Parâmetros e Argumentos](../../../functions/02-parameters-and-arguments/README.pt-BR.md)

## `positional-argument-binding`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
def show_difference(left, right):
    print(left - right)

show_difference(8, 3)
```

**Resposta, a saída exata:**

```text
5
```

**Por quê:** O primeiro argumento se associa a left e o segundo a right. 8 - 3 é 5.

**Aula:** [Parâmetros e Argumentos](../../../functions/02-parameters-and-arguments/README.pt-BR.md)

## `implicit-none-return`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
def announce():
    print("ready")

result = announce()
print(result)
```

**Resposta, a saída exata:**

```text
ready
None
```

**Por quê:** A função imprime ready e chega ao fim sem expressão return. Seu resultado é None, que o chamador então imprime.

**Aula:** [Valores de Retorno](../../../functions/03-return-values/README.pt-BR.md)

## `return-keyword`

Substitua apenas \_\_\_\_ pela palavra-chave Python que envia o valor calculado de volta ao chamador. Digite somente a palavra-chave, sem espaços.

```python
def double(number):
    ____ number * 2
```

**Resposta:** `return`

**Por quê:** return envia a expressão avaliada ao chamador e encerra a chamada atual. print exibiria um valor em vez disso.

**Aula:** [Valores de Retorno](../../../functions/03-return-values/README.pt-BR.md)

## `local-before-assignment`

Qual exceção embutida mais específica é gerada quando show() é chamada?

```python
amount = 3
def show():
    print(amount)
    amount = 7

show()
```

- NameError
- TypeError
- UnboundLocalError
- ValueError

**Resposta:** UnboundLocalError

**Por quê:** A atribuição torna amount local em toda a função. A leitura anterior não está vinculada, então Python gera UnboundLocalError, subclasse de NameError.

**Aula:** [Escopo](../../../functions/04-scope/README.pt-BR.md)

## `local-binding-shadow`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
amount = 3
def show():
    amount = 7
    print(amount)

show()
print(amount)
```

**Resposta, a saída exata:**

```text
7
3
```

**Por quê:** A atribuição dentro de show() cria uma ligação local; o valor do módulo permanece 3.

**Aula:** [Escopo](../../../functions/04-scope/README.pt-BR.md)

## `type-hints-runtime`

O Python rejeita automaticamente toda chamada de função em que um argumento não corresponde à type hint, mesmo sem verificação explícita em runtime.

**Resposta:** falso

**Por quê:** Falso. Type hints descrevem tipos pretendidos e podem apoiar análise estática, mas Python não as impõe por conta própria. O corpo da função ainda pode gerar uma exceção por outro motivo.

**Aula:** [Type Hints](../../../functions/05-type-hints/README.pt-BR.md)

## `default-argument-omission`

Dada def power(base, exponent=2): seguida de um corpo válido, power(4) associa exponent a 2 quando o segundo argumento é omitido.

**Resposta:** verdadeiro

**Por quê:** O padrão armazenado fornece exponent ausente; um argumento explícito poderia substituí-lo.

**Aula:** [Valores Padrão](../../../functions/06-default-values/README.pt-BR.md)

## `mutable-default-reuse`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
def add(value, values=[]):
    values.append(value)
    return values

print(add(1))
print(add(8, []))
print(add(3))
```

**Resposta, a saída exata:**

```text
[1]
[8]
[1, 3]
```

**Por quê:** O argumento omitido reutiliza uma lista padrão. A lista vazia explícita é separada, então seu 8 não afeta o padrão; a lista padrão final é \[1, 3\].

**Aula:** [Valores Padrão](../../../functions/06-default-values/README.pt-BR.md)

## `variadic-collection-shapes`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
def inspect(first, *extras, **options):
    print(first)
    print(extras)
    print(options["mode"])

inspect(5, 6, 7, mode="fast")
```

**Resposta, a saída exata:**

```text
5
(6, 7)
fast
```

**Por quê:** O primeiro parâmetro obrigatório recebe 5. Os argumentos posicionais extras formam a tupla (6, 7); o argumento nomeado extra forma um dicionário contendo mode.

**Aula:** [*args e **kwargs](../../../functions/07-args-and-kwargs/README.pt-BR.md)

## `function-result-pipeline`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
def double(value):
    return value * 2

def add_one(value):
    return value + 1

middle = double(3)
final = add_one(middle)
print(middle, final)
```

**Resposta, a saída exata:**

```text
6 7
```

**Por quê:** double(3) produz 6; add\_one recebe 6 e retorna 7. O valor intermediário permanece 6.

**Aula:** [Funções Trabalhando Juntas](../../../functions/08-functions-working-together/README.pt-BR.md)

## `discarded-return-does-not-rebind`

Se increase(n) apenas retorna n + 1 e não altera estado, chamar increase(score) sem atribuir seu resultado altera o inteiro score do chamador.

**Resposta:** falso

**Por quê:** O inteiro retornado é descartado; seria necessária atribuição para religar o nome do chamador.

**Aula:** [Fluxo de Dados Entre Funções](../../../functions/09-data-flow-between-functions/README.pt-BR.md)

## `parameter-rebind-versus-mutation`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
def change(items):
    items.append(2)
    items = [9]
    return items

original = [1]
result = change(original)
print(original)
print(result)
```

**Resposta, a saída exata:**

```text
[1, 2]
[9]
```

**Por quê:** A primeira chamada altera a lista compartilhada ao adicionar 2. Reatribuir o parâmetro local a \[9\] não muda a ligação do chamador. A lista retornada é separada.

**Aula:** [Fluxo de Dados Entre Funções](../../../functions/09-data-flow-between-functions/README.pt-BR.md)
