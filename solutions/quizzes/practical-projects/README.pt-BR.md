# Projetos Práticos: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `expense-reject-zero`

Pelo contrato do expense tracker, um valor zero é válido.

**Resposta:** falso

**Por quê:** Valores devem ser positivos; zero é rejeitado sem adicionar registro parcial.

**Aula:** [Controle de Despesas](../../../practical-projects/01-expense-tracker/README.pt-BR.md)

## `grade-weight-atomic-rejection`

Avaliações já somam 80% de peso. Uma avaliação individual válida com peso de 30% é enviada. O que deve acontecer?

- Adicionar e informar 110%.
- Reduzir silenciosamente o novo peso para 20%.
- Rejeitar e manter a coleção intacta.
- Apagar todas as avaliações anteriores.

**Resposta:** Rejeitar e manter a coleção intacta.

**Por quê:** A soma futura ultrapassa 100%; rejeite antes de adicionar, mantendo a coleção anterior intacta.

**Aula:** [Calculadora de Notas](../../../practical-projects/02-grade-calculator/README.pt-BR.md)

## `registration-canonical-uniqueness`

Um username normalizado tem estrutura válida, mas já pertence a outro usuário cadastrado. O que o registro deve fazer?

- Rejeitar o duplicado.
- Aceitar porque a sintaxe é válida.
- Substituir a conta original.
- Adicionar sufixo aleatório sem perguntar.

**Resposta:** Rejeitar o duplicado.

**Por quê:** Validade estrutural é distinta da disponibilidade. Rejeite o username canônico duplicado.

**Aula:** [Cadastro de Usuários](../../../practical-projects/03-user-registration/README.pt-BR.md)

## `csv-row-rejection-isolated`

Um CSV possui cabeçalho correto e aspas válidas, mas uma linha tem duração negativa. Como o analisador trata isso?

- Rejeitar todo documento como erro de schema.
- Definir duração zero silenciosamente.
- Aceitar a duração negativa.
- Rejeitar essa linha e manter as válidas.

**Resposta:** Rejeitar essa linha e manter as válidas.

**Por quê:** Duração negativa viola a regra da linha: registre RejectedRow e preserve as demais linhas válidas.

**Aula:** [Analisador CSV](../../../practical-projects/04-csv-analyzer/README.pt-BR.md)

## `report-inclusive-boundaries`

Registros nas datas inicial e final são incluídos na janela deste projeto.

**Resposta:** verdadeiro

**Por quê:** A janela inclui ambos os limites; datas iguais formam janela válida de um dia.

**Aula:** [Gerador de Relatórios](../../../practical-projects/05-report-generator/README.pt-BR.md)

## `organizer-exact-name-atomic-boundary`

Em filesystem Linux case-sensitive, o organizador faz a última varredura de colisão casefold. Um processo externo não cooperativo cria um nome equivalente com caixa diferente pouco antes do commit atômico. Qual garantia é documentada?

- Unicidade case-insensitive atômica é garantida.
- Somente no-replace de nome exato é atômico; unicidade lógica casefold não é garantida contra essa corrida.
- A operação atômica sempre sobrescreve o nome exato existente.
- Windows e Linux oferecem garantias idênticas com descriptors pinados.

**Resposta:** Somente no-replace de nome exato é atômico; unicidade lógica casefold não é garantida contra essa corrida.

**Por quê:** RENAME\_NOREPLACE protege atomicamente o nome exato de destino, não todos os nomes equivalentes por casefold em filesystem case-sensitive.

**Aula:** [Organizador de Arquivos](../../../practical-projects/06-file-organizer/README.pt-BR.md)

## `reconciliation-duplicate-source`

Dois registros na mesma fonte possuem a mesma referência normalizada. Qual comportamento o contrato de reconciliação exige?

- Manter o primeiro.
- Manter o último.
- Somar ambos os valores.
- Levantar ValueError.

**Resposta:** Levantar ValueError.

**Por quê:** Referências duplicadas tornam entrada ambígua; rejeite com ValueError em vez de escolher registro silenciosamente.

**Aula:** [Fluxo Fictício de Conciliação](../../../practical-projects/07-fictional-reconciliation-workflow/README.pt-BR.md)

## `automation-failure-publication`

Uma requisição válida tem sucesso em prepare e process, depois falha em verify. O que seu resultado deve preservar e publicar?

- Publicar saída parcial e marcar sucesso.
- Descartar todas as evidências anteriores.
- Preservar evidências anteriores, ignorar finalize, marcar falha, não publicar saída.
- Executar finalize como se verify tivesse sucesso.

**Resposta:** Preservar evidências anteriores, ignorar finalize, marcar falha, não publicar saída.

**Por quê:** A execução falha; finalize é ignorada, evidências bem-sucedidas anteriores são preservadas e saída não é publicada, pois sucesso integral é exigido.

**Aula:** [Fluxo Simulado de Automação](../../../practical-projects/08-simulated-automation-flow/README.pt-BR.md)
