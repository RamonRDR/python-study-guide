# Textos e Números: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `string-negative-index`

O índice -1 de uma string não vazia lê seu primeiro caractere.

**Resposta:** falso

**Por quê:** Índices negativos contam a partir do final; -1 seleciona o último caractere.

**Aula:** [Criação e indexação de strings](../../../strings-and-numbers/01-string-creation-and-indexing/README.pt-BR.md)

## `string-slice-exclusive-stop`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print("planet"[1:4])
```

**Resposta, a saída exata:**

```text
lan
```

**Por quê:** Os índices 1 a 3 são selecionados; o índice 4 é excluído.

**Aula:** [Criação e indexação de strings](../../../strings-and-numbers/01-string-creation-and-indexing/README.pt-BR.md)

## `string-zero-index`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print("orbit"[0])
```

**Resposta, a saída exata:**

```text
o
```

**Por quê:** O índice 0 lê o primeiro caractere.

**Aula:** [Criação e indexação de strings](../../../strings-and-numbers/01-string-creation-and-indexing/README.pt-BR.md)

## `replace-does-not-mutate`

Chamar text.replace("a", "b") sem atribuir seu resultado altera a string original referenciada por text.

**Resposta:** falso

**Por quê:** replace retorna a string transformada; a string original é imutável.

**Aula:** [Métodos comuns de strings](../../../strings-and-numbers/02-common-string-methods/README.pt-BR.md)

## `split-preserves-empty-fields`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
parts = "red||blue".split("|")
print("/".join(parts))
```

**Resposta, a saída exata:**

```text
red//blue
```

**Por quê:** Um separador explícito preserva o campo vazio entre delimitadores adjacentes; join insere / entre os três campos.

**Aula:** [Métodos comuns de strings](../../../strings-and-numbers/02-common-string-methods/README.pt-BR.md)

## `strip-surrounding-whitespace`

Substitua \_\_\_\_ pelo método de string que remove espaços em branco de ambas as extremidades por padrão. Digite apenas o nome do método.

```python
clean = "  blue sky  ".____()
```

**Resposta:** `strip`

**Por quê:** strip() remove espaços em branco ao redor, não o espaço interno.

**Aula:** [Métodos comuns de strings](../../../strings-and-numbers/02-common-string-methods/README.pt-BR.md)

## `division-zero-error`

Qual exceção esta expressão gera?

```python
print(5 / 0)
```

- TypeError
- ZeroDivisionError
- ValueError
- NameError

**Resposta:** ZeroDivisionError

**Por quê:** Divisão por zero gera ZeroDivisionError.

**Aula:** [int, float e bool](../../../strings-and-numbers/03-int-float-and-bool/README.pt-BR.md)

## `negative-floor-remainder`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print(-8 // 3, -8 % 3)
```

**Resposta, a saída exata:**

```text
-3 1
```

**Por quê:** A divisão pelo piso arredonda em direção ao infinito negativo: -8 // 3 é -3. O resto correspondente é 1, pois -8 = (-3) × 3 + 1.

**Aula:** [int, float e bool](../../../strings-and-numbers/03-int-float-and-bool/README.pt-BR.md)

## `positive-remainder`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print(17 % 5)
```

**Resposta, a saída exata:**

```text
2
```

**Por quê:** 17 = 5 × 3 + 2; % retorna 2.

**Aula:** [int, float e bool](../../../strings-and-numbers/03-int-float-and-bool/README.pt-BR.md)

## `true-division-integers`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print(8 / 4)
```

**Resposta, a saída exata:**

```text
2.0
```

**Por quê:** A divisão verdadeira de 8 por 4 produz o float 2.0, embora o quociente seja inteiro.

**Aula:** [int, float e bool](../../../strings-and-numbers/03-int-float-and-bool/README.pt-BR.md)

## `absolute-distance-zero`

Substitua \_\_\_\_ pela função embutida que retorna a magnitude deste inteiro negativo. Digite apenas o nome da função.

```python
magnitude = ____(-11)
```

**Resposta:** `abs`

**Por quê:** abs(-11) retorna 11, a distância até zero.

**Aula:** [Funções numéricas embutidas](../../../strings-and-numbers/04-numeric-builtins/README.pt-BR.md)

## `round-ties-to-even`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print(round(6.5))
print(round(7.5))
```

**Resposta, a saída exata:**

```text
6
8
```

**Por quê:** Para empates exatos, round escolhe o inteiro par mais próximo: 6 e 8.

**Aula:** [Funções numéricas embutidas](../../../strings-and-numbers/04-numeric-builtins/README.pt-BR.md)
