# Fundamentos: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `source-file-extension`

Um arquivo .py normalmente armazena código-fonte Python.

**Resposta:** verdadeiro

**Por quê:** A extensão identifica o formato usual do arquivo-fonte; o interpretador executa seu conteúdo.

**Aula:** [Como o Python executa um programa](../../../fundamentals/01-how-python-runs-a-program/README.pt-BR.md)

## `input-digits-text`

Quando input() lê os caracteres 42 digitados pelo usuário, retorna a string "42" sem convertê-la em inteiro.

**Resposta:** verdadeiro

**Por quê:** input() retorna texto; conversão numérica exige operação separada.

**Aula:** [print() e input()](../../../fundamentals/02-print-and-input/README.pt-BR.md)

## `print-custom-separator`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print("A", "B", sep="/")
```

**Resposta, a saída exata:**

```text
A/B
```

**Por quê:** sep insere / entre os dois valores; o final padrão continua sendo uma quebra de linha.

**Aula:** [print() e input()](../../../fundamentals/02-print-and-input/README.pt-BR.md)

## `print-literal`

Preveja a saída padrão exata. Digite o texto sem aspas e inclua a quebra de linha final. Finais de linha são normalizados para LF.

```python
print("Ready")
```

**Resposta, a saída exata:**

```text
Ready
```

**Por quê:** print() exibe o conteúdo da string, não as aspas do código-fonte. Por padrão, acrescenta uma quebra de linha.

**Aula:** [print() e input()](../../../fundamentals/02-print-and-input/README.pt-BR.md)

## `assignment-symbol`

Substitua apenas \_\_\_\_ pelo operador de atribuição. Digite somente o símbolo, sem espaços.

```python
score ____ 8
```

**Resposta:** `=`

**Por quê:** = associa o valor avaliado à direita ao nome à esquerda.

**Aula:** [Variáveis e nomenclatura](../../../fundamentals/03-variables-and-naming/README.pt-BR.md)

## `reassignment-order`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
score = 4
score = score + 3
print(score)
```

**Resposta, a saída exata:**

```text
7
```

**Por quê:** O lado direito usa o score anterior 4; seu resultado 7 é atribuído novamente a score antes da impressão.

**Aula:** [Variáveis e nomenclatura](../../../fundamentals/03-variables-and-naming/README.pt-BR.md)

## `decimal-literal-type`

O literal 2.5 cria um valor do tipo float.

**Resposta:** verdadeiro

**Por quê:** Um literal numérico com ponto decimal, como 2.5, é um valor de ponto flutuante.

**Aula:** [Tipos de dados embutidos](../../../fundamentals/04-built-in-data-types/README.pt-BR.md)

## `quoted-digits-type`

Qual é o tipo embutido do literal "12"?

- int
- float
- str
- bool

**Resposta:** str

**Por quê:** Aspas criam uma string mesmo quando seus caracteres são algarismos.

**Aula:** [Tipos de dados embutidos](../../../fundamentals/04-built-in-data-types/README.pt-BR.md)

## `bool-int-exact-versus-compatible`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print(isinstance(True, int))
print(type(True) is int)
print(type(True) is bool)
```

**Resposta, a saída exata:**

```text
True
False
True
```

**Por quê:** bool é subclasse de int, então isinstance(True, int) é verdadeiro, mas type(True) is int é falso. O tipo exato é bool.

**Aula:** [type() e isinstance()](../../../fundamentals/05-type-and-isinstance/README.pt-BR.md)

## `exact-type-function`

Substitua apenas \_\_\_\_ pela função embutida que informa o tipo exato de value em runtime. Digite seu nome sem parênteses ou espaços.

```python
value = 9
kind = ____(value)
```

**Resposta:** `type`

**Por quê:** type(value) retorna seu objeto de tipo exato; isinstance() testa compatibilidade com um tipo fornecido.

**Aula:** [type() e isinstance()](../../../fundamentals/05-type-and-isinstance/README.pt-BR.md)

## `integer-text-conversion`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print(int("14") + 1)
```

**Resposta, a saída exata:**

```text
15
```

**Por quê:** int converte a string no inteiro 14, portanto a soma produz 15.

**Aula:** [Conversão de tipos](../../../fundamentals/06-type-conversion/README.pt-BR.md)

## `nonempty-false-text`

bool("False") retorna False porque interpreta a palavra inglesa.

**Resposta:** falso

**Por quê:** bool testa valor-verdade em vez de interpretar palavras. Uma string não vazia é verdadeira nesse teste.

**Aula:** [Conversão de tipos](../../../fundamentals/06-type-conversion/README.pt-BR.md)
