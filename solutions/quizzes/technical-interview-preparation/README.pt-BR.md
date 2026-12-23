# Preparação para entrevistas técnicas: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `instance-initialization-role`

\_\_init\_\_ inicializa uma instância já criada.

**Resposta:** verdadeiro

**Por quê:** \_\_init\_\_ inicializa o estado; \_\_new\_\_ é o mecanismo de criação.

**Aula:** [Classes e objetos](../../../technical-interview-preparation/05-classes-and-objects/README.pt-BR.md)

## `classmethod-subclass-factory`

Um classmethod herdado deve criar instância da subclasse chamadora. O que deve chamar?

- Base(label)
- self(label)
- cls(label)

**Resposta:** cls(label)

**Por quê:** cls é a classe vinculada à chamada; cls(label) respeita a subclasse chamadora se o construtor for compatível.

**Aula:** [Atributos, métodos e comportamento de objetos](../../../technical-interview-preparation/06-attributes-methods-and-object-behavior/README.pt-BR.md)

## `composition-replaceable-collaborator`

Um notificador deve usar canais diferentes, incluindo fake em testes, todos respeitando o contrato send. Qual desenho facilita substituição diretamente?

- Herde separadamente de todo canal concreto.
- Receba objeto de canal compatível e delegue.
- Fixe um canal dentro de cada método.

**Resposta:** Receba objeto de canal compatível e delegue.

**Por quê:** Composição recebe colaborador compatível e delega send; classe base compartilhada não é exigida por duck typing.

**Aula:** [Herança, polimorfismo e composição](../../../technical-interview-preparation/07-inheritance-polymorphism-and-composition/README.pt-BR.md)

## `deepcopy-preserves-internal-alias`

Duas chaves de dicionário referem-se à mesma lista comum. Após deepcopy do dicionário, o que vale para as listas copiadas?

- Cada chave copiada recebe lista diferente.
- Ambas chaves ainda referenciam a lista original.
- Ambas chaves compartilham uma lista copiada, não a original.

**Resposta:** Ambas chaves compartilham uma lista copiada, não a original.

**Por quê:** O memo de deepcopy preserva o alias interno: ambas chaves copiadas referem-se a uma nova lista, separada da original.

**Aula:** [Identidade de objetos, referências e cópias](../../../technical-interview-preparation/09-object-identity-references-and-copying/README.pt-BR.md)

## `reachable-cache-retention`

Um cache global alcançável cresce continuamente; gc.collect() não reduz as entradas retidas. Qual primeira correção é mais adequada?

- Force coleta após cada acesso.
- Desative toda coleta de ciclos.
- Limite retenção e meça crescimento das alocações.
- Suponha RSS estável como prova de ausência de retenção.

**Resposta:** Limite retenção e meça crescimento das alocações.

**Por quê:** Objetos alcançáveis não são lixo. Defina expulsão/orçamento de recursos, remova referências desnecessárias e meça alocações; coleta não garante RSS menor.

**Aula:** [Gerenciamento de memória em Python](../../../technical-interview-preparation/10-python-memory-management/README.pt-BR.md)

## `exhausted-generator-next`

Qual exceção é levantada pela última chamada next()?

```python
stream = (x for x in [7])
next(stream)
next(stream)
```

- IndexError
- StopIteration
- ValueError
- TypeError

**Resposta:** StopIteration

**Por quê:** O gerador está esgotado após o primeiro valor; next() sinaliza esgotamento com StopIteration.

**Aula:** [Iteradores, geradores e comprehensions](../../../technical-interview-preparation/11-iterators-generators-and-comprehensions/README.pt-BR.md)

## `closure-late-binding-snapshot`

Complete a lista de parâmetros da lambda para cada função capturar seu inteiro imutável no momento da criação. Digite apenas o trecho faltante, sem espaços.

```python
functions = []
for i in range(3):
    functions.append(lambda ____: i)
assert [f() for f in functions] == [0, 1, 2]
```

**Resposta:** `i=i`

**Por quê:** Um argumento padrão i=i avalia o inteiro atual ao criar a lambda, em vez de buscar a vinculação final depois.

**Aula:** [Closures e decorators](../../../technical-interview-preparation/12-closures-and-decorators/README.pt-BR.md)

## `context-exit-false-propagation`

Após entrada bem-sucedida, retornar False de \_\_exit\_\_ suprime automaticamente exceção levantada pelo corpo with.

**Resposta:** falso

**Por quê:** False ou None deixa a exceção do corpo propagar, desde que exit não levante outra.

**Aula:** [Gerenciadores de contexto](../../../technical-interview-preparation/13-context-managers/README.pt-BR.md)

## `gil-compound-invariant`

No CPython 3.13 convencional, várias threads atualizam contador compartilhado por leitura-modificação-escrita. Qual abordagem preserva o invariante escolhido?

- Confie apenas no GIL.
- Proteja apenas a leitura.
- Mantenha lock compartilhado durante a atualização inteira.

**Resposta:** Mantenha lock compartilhado durante a atualização inteira.

**Por quê:** Todas as atualizações cooperantes devem manter o mesmo lock durante a operação composta. GIL não garante atomicidade da aplicação.

**Aula:** [Concorrência, paralelismo e GIL](../../../technical-interview-preparation/14-concurrency-parallelism-and-the-gil/README.pt-BR.md)

## `http-get-retrieval`

Qual método HTTP expressa recuperar representação de recurso sem solicitar mudança de estado?

- POST
- PUT
- DELETE
- GET

**Resposta:** GET

**Por quê:** GET destina-se à recuperação e é seguro e idempotente.

**Aula:** [HTTP, REST e fundamentos de backend](../../../technical-interview-preparation/16-http-rest-and-backend-fundamentals/README.pt-BR.md)

## `authentication-not-object-authorization`

Um login verificado por si só autoriza ler toda nota protegida de outro usuário.

**Resposta:** falso

**Por quê:** Autenticação estabelece identidade; autorização em nível de objeto também verifica acesso à nota específica.

**Aula:** [Contratos de API, autenticação e autorização](../../../technical-interview-preparation/17-api-contracts-authentication-and-authorization/README.pt-BR.md)

## `sql-check-null-constraint`

Uma coluna SQL obrigatória minutes deve ter valor positivo e não pode ser NULL. Quais restrições expressam ambas regras?

- CHECK (minutes > 0)
- NOT NULL
- NOT NULL CHECK (minutes > 0)
- UNIQUE

**Resposta:** NOT NULL CHECK (minutes > 0)

**Por quê:** CHECK(minutes > 0) verifica o predicado positivo mas não exclui NULL sozinho; acrescente NOT NULL.

**Aula:** [Bancos de dados relacionais e SQL](../../../technical-interview-preparation/18-relational-databases-and-sql/README.pt-BR.md)

## `left-join-zero-child-count`

Conte tarefas concluídas por grupo, incluindo grupos sem tarefas concluídas. Qual desenho de consulta preserva esses grupos?

- LEFT JOIN, filtro em WHERE, COUNT(tasks.id).
- LEFT JOIN, filtro em ON, COUNT(\*).
- INNER JOIN, filtro em ON, COUNT(tasks.id).
- LEFT JOIN, filtro em ON, COUNT(tasks.id).

**Resposta:** LEFT JOIN, filtro em ON, COUNT(tasks.id).

**Por quê:** LEFT JOIN com tasks.done = 1 em ON preserva grupos sem correspondência; COUNT(tasks.id) ignora linhas estendidas com NULL e GROUP BY pela identidade separa nomes.

**Aula:** [Joins, agregações e relacionamentos de dados](../../../technical-interview-preparation/19-joins-aggregations-and-data-relationships/README.pt-BR.md)

## `transaction-failed-credit-rollback`

Na transferência didática, o débito condicional teve sucesso mas a conta destino não existe. Com a transação dedicada documentada, o que deve ocorrer?

- Confirme somente o débito.
- Reverta o débito e informe falha.
- Ignore conta ausente e informe sucesso.

**Resposta:** Reverta o débito e informe falha.

**Por quê:** Levante falha e reverta o débito não confirmado; a transferência é atômica sob seu contrato de transação.

**Aula:** [Transações, índices e segurança em SQL](../../../technical-interview-preparation/20-transactions-indexes-and-sql-safety/README.pt-BR.md)
