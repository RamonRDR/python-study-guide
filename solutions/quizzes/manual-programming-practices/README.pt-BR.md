# Prática manual e engenharia de software: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `predict-before-execution`

Anotar uma entrada pequena e saída esperada à mão antes de executar ajuda a revelar mal-entendidos.

**Resposta:** verdadeiro

**Por quê:** Uma previsão explícita fornece evidência para comparar com o resultado obtido.

**Aula:** [Programação manual e depuração](../../../manual-programming-practices/01-manual-coding-and-debugging/README.pt-BR.md)

## `traceback-diagnosis-first`

Uma função falha em runtime com traceback. Qual abordagem diagnóstica inicial corresponde à aula?

- Capturar todas as exceções e ignorá-las.
- Reescrever imediatamente todo programa.
- Ler a exceção final e inspecionar o frame relevante.
- Alterar várias linhas aleatoriamente.

**Resposta:** Ler a exceção final e inspecionar o frame relevante.

**Por quê:** Leia tipo e mensagem da exceção, identifique o frame relevante e depois inspecione valores e tipos.

**Aula:** [Programação manual e depuração](../../../manual-programming-practices/01-manual-coding-and-debugging/README.pt-BR.md)

## `acceptance-observable-evidence`

Critérios de aceite conectam requisitos a comportamento esperado observável.

**Resposta:** verdadeiro

**Por quê:** Critérios de aceite transformam requisitos em resultados verificáveis.

**Aula:** [Desenvolvimento orientado por especificações](../../../manual-programming-practices/02-specification-driven-development/README.pt-BR.md)

## `sdd-exact-int-contract`

O exercício de progresso de leitura aceita somente valores do tipo int nativo exato. O que remaining\_pages(True, 0) deve fazer?

- Retornar 1
- ValueError
- Retornar 0
- TypeError

**Resposta:** TypeError

**Por quê:** True é bool, não int exato. O exercício o rejeita deliberadamente com TypeError.

**Aula:** [Desenvolvimento orientado por especificações](../../../manual-programming-practices/02-specification-driven-development/README.pt-BR.md)

## `sdd-type-before-range`

Pelo contrato documentado de progresso de leitura, total\_pages é -3 e pages\_read é "7". Qual falha tem precedência?

- TypeError
- ValueError
- IndexError
- Nenhuma exceção

**Resposta:** TypeError

**Por quê:** O contrato verifica tipos exatos antes de intervalos, então o argumento string causa TypeError apesar do total negativo.

**Aula:** [Desenvolvimento orientado por especificações](../../../manual-programming-practices/02-specification-driven-development/README.pt-BR.md)

## `tdd-red-first`

Na etapa Red, um teste de comportamento ausente deve ser executado antes de implementá-lo.

**Resposta:** verdadeiro

**Por quê:** Observar a falha pretendida demonstra que o teste detecta comportamento ausente.

**Aula:** [Desenvolvimento orientado por testes](../../../manual-programming-practices/03-test-driven-development/README.pt-BR.md)

## `tdd-refactor-preserve-behavior`

Todos os testes especificados passam. Você quer remover código duplicado sem mudar comportamento. O que fazer?

- Refatorar e pular testes.
- Refatorar em passos pequenos e executar a suíte novamente.
- Excluir testes que falharem após a alteração.
- Alterar saídas especificadas sem aprovação.

**Resposta:** Refatorar em passos pequenos e executar a suíte novamente.

**Por quê:** Refatore a estrutura e execute novamente a suíte para conferir que o comportamento especificado permanece igual.

**Aula:** [Desenvolvimento orientado por testes](../../../manual-programming-practices/03-test-driven-development/README.pt-BR.md)

## `green-ci-not-complete-proof`

Um CI aprovado prova que todo requisito está correto, portanto code review e evidências de aceite são desnecessários.

**Resposta:** falso

**Por quê:** CI executa verificações configuradas; revisão ainda compara mudança com requisitos, riscos, limites e evidências.

**Aula:** [Fluxo profissional de Python](../../../manual-programming-practices/04-professional-workflow/README.pt-BR.md)
