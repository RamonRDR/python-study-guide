# Resolução de problemas e live coding: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `qualifying-minute-sum`

Para tempos \[19, 20, 21, 2\], some os minutos dos dias que atingem a meta de 20 minutos.

- 2
- 41
- 62
- 20

**Resposta:** 41

**Por quê:** 20 e 21 se qualificam; a soma é 41.

**Aula:** [Fundamentos de resolução de problemas](../../../problem-solving-and-live-coding/01-problem-solving-fundamentals/README.pt-BR.md)

## `capacity-inclusive-boundary`

Com inteiros válidos, um grupo exatamente igual à capacidade deve ser rejeitado.

**Resposta:** falso

**Por quê:** A capacidade é inclusiva; um grupo que a preenche é aceito.

**Aula:** [Restrições e casos de borda](../../../problem-solving-and-live-coding/02-constraints-and-edge-cases/README.pt-BR.md)

## `big-o-not-seconds`

Um limite O(n) especifica o número exato de segundos para cada tamanho de entrada.

**Resposta:** falso

**Por quê:** Big O descreve crescimento assintótico, não segundos decorridos.

**Aula:** [Complexidade algorítmica](../../../problem-solving-and-live-coding/03-algorithmic-complexity/README.pt-BR.md)

## `repeated-lookup-tradeoff`

Muitas consultas de pertencimento reutilizam uma coleção de n itens hashable distintos de tamanho limitado. Qual trade-off é adequado?

- Um set não exige espaço extra.
- Um set garante consulta constante no pior caso.
- Trocar espaço e custo inicial por consulta esperada mais rápida.

**Resposta:** Trocar espaço e custo inicial por consulta esperada mais rápida.

**Por quê:** Um set hash usa O(n) de espaço auxiliar e consulta O(1) esperada sob hipóteses usuais de hashing; construí-lo tem custo.

**Aula:** [Complexidade algorítmica](../../../problem-solving-and-live-coding/03-algorithmic-complexity/README.pt-BR.md)

## `recursive-sum-trace`

Preveja a saída impressa exata, incluindo a quebra de linha final.

```python
def total(n):
    if n == 0:
        return 0
    return n + total(n - 1)

print(total(4))
```

**Resposta, a saída exata:**

```text
10
```

**Por quê:** O caso base retorna zero; o retorno das chamadas soma 1, 2, 3 e 4, dando 10.

**Aula:** [Recursividade](../../../problem-solving-and-live-coding/04-recursion/README.pt-BR.md)

## `binary-first-match-boundary`

Em busca binária semiaberta do primeiro índice com valor pelo menos alvo, values\[mid\] == target. Como mudar o intervalo?

- left = mid + 1
- right = mid
- return mid

**Resposta:** right = mid

**Por quê:** Defina right = mid; pode haver valor igual anterior, preservando o invariante de limite inferior.

**Aula:** [Algoritmos de busca](../../../problem-solving-and-live-coding/05-searching-algorithms/README.pt-BR.md)

## `insertion-stable-shift`

Para manter insertion sort estável para registros de chaves iguais, quais registros anteriores devem ser deslocados?

- >=
- \<
- >
- ==

**Resposta:** >

**Por quê:** Desloque chaves estritamente maiores, não iguais, preservando ordem relativa original.

**Aula:** [Algoritmos de ordenação](../../../problem-solving-and-live-coding/06-sorting-algorithms/README.pt-BR.md)

## `rolling-window-update`

Uma janela fixa avança uma posição à direita. Qual atualização evita somar a janela inteira novamente?

- total + outgoing + incoming
- total - outgoing - incoming
- total - outgoing + incoming

**Resposta:** total - outgoing + incoming

**Por quê:** Subtraia o valor que sai e some o que entra; a janela mantém seu tamanho.

**Aula:** [Padrões de resolução de problemas](../../../problem-solving-and-live-coding/07-problem-solving-patterns/README.pt-BR.md)

## `distinct-window-monotonic`

Em Maior Substring sem Repetição, left é 2 e o caractere atual apareceu pela última vez no índice 0. Qual novo limite mantém o invariante?

- 1
- 0
- 2
- 3

**Resposta:** 2

**Por quê:** Use max(left, previous + 1), obtendo 2. Uma ocorrência fora da janela não deve mover left para trás.

**Aula:** [Desafios de strings e números](../../../problem-solving-and-live-coding/08-strings-and-numbers/README.pt-BR.md)

## `flatten-shared-accumulator`

Para Achatar Listas Aninhadas, qual desenho recursivo evita cópias repetidas preservando duplicatas e ordem em profundidade?

- Colete folhas em um set.
- Passe uma lista de saída pelas chamadas recursivas.
- Ordene todas as folhas após a travessia.

**Resposta:** Passe uma lista de saída pelas chamadas recursivas.

**Por quê:** Use uma nova lista de resultado; visite listas internas imediatamente e acrescente cada folha uma vez.

**Aula:** [Desafios de funções e recursividade](../../../problem-solving-and-live-coding/10-functions-and-recursion/README.pt-BR.md)

## `binary-target-exclusive-end`

Em Intervalo Binário do Alvo, o primeiro valor >= alvo está no índice 2 e é igual ao alvo. O primeiro valor > alvo está no índice 6. Qual par inclusivo é retornado?

- \[2, 6\]
- \[2, 5\]
- \[-1, -1\]
- \[3, 5\]

**Resposta:** \[2, 5\]

**Por quê:** O limite superior é exclusivo; subtraia um, obtendo \[2, 5\].

**Aula:** [Desafios de busca e ordenação](../../../problem-solving-and-live-coding/11-searching-and-sorting/README.pt-BR.md)

## `pair-duplicate-multiplicity`

Em Multiplicidade de Pares Ordenados, quantos pares de índices i \< j em \[1, 1, 1, 4, 4\] somam 5?

- 1
- 2
- 5
- 6

**Resposta:** 6

**Por quê:** Há três posições com 1 e duas com 4; 3 \* 2 = 6 pares de índices distintos.

**Aula:** [Desafios de algoritmos e complexidade](../../../problem-solving-and-live-coding/12-algorithms-and-complexity/README.pt-BR.md)

## `negative-window-initialization`

Em Depurar Janela Negativa, best começa em max(0, total). Qual mudança corrige janelas só negativas sem alterar a atualização móvel?

- best = 0
- best = total
- best = abs(total)

**Resposta:** best = total

**Por quê:** Inicialize best = total após calcular a primeira janela real, pois zero pode não ser soma válida.

**Aula:** [Desafios de depuração](../../../problem-solving-and-live-coding/13-debugging-challenges/README.pt-BR.md)

## `inventory-order-and-delta`

Reconciliação de Estoque recebe expected \[\["b",2\],\["a",1\],\["b",3\]\] e actual \[\["a",1\],\["c",2\],\["b",4\]\]. Qual saída segue o contrato?

- \[\["b",5,4,1\],\["c",0,2,-2\]\]
- \[\["c",0,2,2\],\["b",5,4,-1\]\]
- \[\["b",5,4,-1\],\["c",0,2,2\]\]

**Resposta:** \[\["b",5,4,-1\],\["c",0,2,2\]\]

**Por quê:** Agregue b para esperado 5 e real 4, delta -1; a é igual e omitido; c é exclusivo de actual com delta 2. Preserve a ordem de expected primeiro.

**Aula:** [Desafios mistos](../../../problem-solving-and-live-coding/15-mixed-challenges/README.pt-BR.md)
