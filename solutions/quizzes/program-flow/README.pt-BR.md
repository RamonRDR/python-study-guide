# Fluxo do Programa: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `boolean-precedence`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print(not False and False or True)
```

**Resposta, a saída exata:**

```text
True
```

**Por quê:** not False é True, depois True and False é False; o or True final torna o resultado True.

**Aula:** [Condições, Comparações e Lógica Booleana](../../../program-flow/01-conditions-comparisons-and-boolean-logic/README.pt-BR.md)

## `chained-comparison-boundary`

A expressão 2 \<= 2 \< 5 é True.

**Resposta:** verdadeiro

**Por quê:** A primeira comparação inclui igualdade; a segunda é estrita. Ambas valem.

**Aula:** [Condições, Comparações e Lógica Booleana](../../../program-flow/01-conditions-comparisons-and-boolean-logic/README.pt-BR.md)

## `short-circuit-operand-result`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
print(0 and 9 / 0)
print("" or "ready")
```

**Resposta, a saída exata:**

```text
0
ready
```

**Por quê:** 0 é falsy, então and retorna 0 sem dividir. A string vazia é falsy, então or retorna a string alternativa.

**Aula:** [Condições, Comparações e Lógica Booleana](../../../program-flow/01-conditions-comparisons-and-boolean-logic/README.pt-BR.md)

## `conditional-chain-one-branch`

Em uma única cadeia if/elif, toda condição truthy executa seu ramo.

**Resposta:** falso

**Por quê:** O primeiro ramo truthy é selecionado e o restante da cadeia é ignorado.

**Aula:** [if, elif e else](../../../program-flow/02-if-elif-and-else/README.pt-BR.md)

## `overlapping-threshold-order`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
points = 25
if points >= 10:
    print("basic")
elif points >= 20:
    print("advanced")
```

**Resposta, a saída exata:**

```text
basic
```

**Por quê:** O limite mais amplo >= 10 corresponde primeiro, então o ramo >= 20 posterior não é alcançado.

**Aula:** [if, elif e else](../../../program-flow/02-if-elif-and-else/README.pt-BR.md)

## `match-guard-fallthrough`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
event = ("size", 3)
match event:
    case ("size", amount) if amount >= 5:
        print("large", amount)
    case ("size", amount):
        print("small", amount)
    case _:
        print("unknown")
```

**Resposta, a saída exata:**

```text
small 3
```

**Por quê:** A tupla corresponde ao primeiro padrão, mas 3 falha no guard >= 5. O segundo padrão de tupla corresponde, produzindo small 3.

**Aula:** [match e case: Correspondência de Padrões Estruturais](../../../program-flow/03-match-and-case/README.pt-BR.md)

## `match-or-alternatives`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
match "retry":
    case "repeat" | "retry":
        print("again")
    case _:
        print("other")
```

**Resposta, a saída exata:**

```text
again
```

**Por quê:** O padrão OR corresponde a qualquer literal. retry corresponde à segunda alternativa.

**Aula:** [match e case: Correspondência de Padrões Estruturais](../../../program-flow/03-match-and-case/README.pt-BR.md)

## `match-wildcard`

Substitua \_\_\_\_ pelo padrão curinga que corresponde a qualquer sujeito restante sem vincular um nome. Digite somente o símbolo.

```python
match "pause":
    case "start":
        result = "go"
    case ____:
        result = "other"
```

**Resposta:** `_`

**Por quê:** O sublinhado \_ é o padrão curinga; não captura um nome.

**Aula:** [match e case: Correspondência de Padrões Estruturais](../../../program-flow/03-match-and-case/README.pt-BR.md)

## `for-accumulator-initial-value`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
total = 10
for value in [2, 3, 4]:
    total += value
print(total)
```

**Resposta, a saída exata:**

```text
19
```

**Por quê:** O acumulador começa em 10, depois soma 2, 3 e 4, chegando a 19.

**Aula:** [Loops for e Iteração](../../../program-flow/04-for-loops-and-iteration/README.pt-BR.md)

## `for-item-driven`

Um loop for do Python pode processar cada item de uma lista diretamente, sem manter manualmente um índice numérico.

**Resposta:** verdadeiro

**Por quê:** for obtém o próximo item do iterável e o associa ao alvo.

**Aula:** [Loops for e Iteração](../../../program-flow/04-for-loops-and-iteration/README.pt-BR.md)

## `enumerate-default-start`

enumerate(items) começa sua contagem em 1 quando start não é informado.

**Resposta:** falso

**Por quê:** O início padrão é 0; start=1 é uma alternativa explícita.

**Aula:** [range(), enumerate() e zip()](../../../program-flow/05-range-enumerate-and-zip/README.pt-BR.md)

## `range-stop`

Preveja a saída padrão exata. Coloque cada número impresso em sua própria linha, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
for number in range(2, 6, 2):
    print(number)
```

**Resposta, a saída exata:**

```text
2
4
```

**Por quê:** A progressão começa em 2 e avança de 2 em 2. Imprime 2 e 4. O limite stop 6 é excluído mesmo sendo múltiplo do passo.

**Aula:** [range(), enumerate() e zip()](../../../program-flow/05-range-enumerate-and-zip/README.pt-BR.md)

## `while-initial-false`

Se a condição de while inicialmente for falsa, seu corpo ainda executa uma vez.

**Resposta:** falso

**Por quê:** while testa antes de cada execução, inclusive a primeira; condição inicialmente falsa significa zero execuções do corpo.

**Aula:** [Loops while e Repetição Guiada por Estado](../../../program-flow/06-while-loops-and-state-driven-repetition/README.pt-BR.md)

## `while-state-overshoot`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
value = 1
while value < 8:
    value += 3
print(value)
```

**Resposta, a saída exata:**

```text
10
```

**Por quê:** A condição é verdadeira em 1, 4 e 7. O próximo valor é 10, que falha na condição; o valor final impresso é 10.

**Aula:** [Loops while e Repetição Guiada por Estado](../../../program-flow/06-while-loops-and-state-driven-repetition/README.pt-BR.md)

## `loop-else-break-versus-continue`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
for n in [1, 2, 3]:
    if n == 2:
        continue
    print(n)
else:
    print("done")
for n in [1, 2, 3]:
    if n == 2:
        break
    print(n)
else:
    print("done")
```

**Resposta, a saída exata:**

```text
1
3
done
1
```

**Por quê:** O primeiro loop pula 2 e se esgota normalmente, então imprime done. O segundo para em 2 com break, pulando seu else.

**Aula:** [break, continue e else de Loops](../../../program-flow/07-break-continue-and-loop-else/README.pt-BR.md)

## `combined-classification-loop`

Preveja a saída padrão exata, incluindo a quebra de linha final. Finais de linha são normalizados para LF.

```python
for value in [-2, 0, 5]:
    if value < 0:
        print("low")
    elif value == 0:
        print("zero")
    else:
        print("high")
```

**Resposta, a saída exata:**

```text
low
zero
high
```

**Por quê:** Cada item recebe um rótulo: -2 é low, 0 é zero e 5 é high. O loop processa todos em ordem.

**Aula:** [Escolhendo e Combinando o Fluxo do Programa](../../../program-flow/08-choosing-and-combining-program-flow/README.pt-BR.md)
