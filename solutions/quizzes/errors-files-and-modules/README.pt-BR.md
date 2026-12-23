# Erros, Arquivos e Módulos: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `catch-invalid-integer`

Qual exceção o handler deve capturar para int("oak")?

- TypeError
- ValueError
- NameError
- IndexError

**Resposta:** ValueError

**Por quê:** A entrada é texto com valor numérico inválido, então int gera ValueError.

**Aula:** [Tratando Exceções com try, except, else e finally](../../../errors-files-and-modules/01-try-except-else-finally/README.pt-BR.md)

## `finally-propagates-unhandled`

Um bloco try gera ZeroDivisionError. Nenhum handler corresponde, e finally termina normalmente. O que acontece?

- A exceção é suprimida silenciosamente.
- A limpeza é ignorada.
- A limpeza executa, depois a exceção se propaga.
- O bloco try reinicia.

**Resposta:** A limpeza executa, depois a exceção se propaga.

**Por quê:** A limpeza executa, depois a exceção não tratada se propaga. finally não é por si só um handler.

**Aula:** [Tratando Exceções com try, except, else e finally](../../../errors-files-and-modules/01-try-except-else-finally/README.pt-BR.md)

## `try-else-success-only`

A cláusula else de try executa quando seu bloco try termina normalmente, sem exceção ou saída antecipada do fluxo.

**Resposta:** verdadeiro

**Por quê:** else representa conclusão normal do bloco protegido, não tratamento bem-sucedido de exceção.

**Aula:** [Tratando Exceções com try, except, else e finally](../../../errors-files-and-modules/01-try-except-else-finally/README.pt-BR.md)

## `raise-keyword`

Preencha \_\_\_\_ com a palavra-chave que levanta explicitamente a exceção. Digite apenas a palavra-chave.

```python
____ ValueError("invalid quantity")
```

**Resposta:** `raise`

**Por quê:** raise transfere controle ao levantar a instância de exceção especificada.

**Aula:** [Levantando Exceções e Criando Exceções Personalizadas](../../../errors-files-and-modules/02-raise-and-custom-exceptions/README.pt-BR.md)

## `value-error-contract`

Um percentual aceita inteiros de 0 a 100; o chamador fornece o inteiro 140. Qual exceção embutida melhor expressa a violação do contrato de valor?

- ValueError
- TypeError
- KeyError
- ImportError

**Resposta:** ValueError

**Por quê:** O tipo é aceitável, mas o valor específico é inválido para o contrato: ValueError.

**Aula:** [Levantando Exceções e Criando Exceções Personalizadas](../../../errors-files-and-modules/02-raise-and-custom-exceptions/README.pt-BR.md)

## `append-preserve-existing-file`

Você precisa acrescentar uma linha a um arquivo texto existente sem substituir seu conteúdo. Qual modo de open se encaixa?

- r
- w
- a
- x

**Resposta:** a

**Por quê:** O modo a acrescenta novas escritas ao final, ao contrário de w que trunca arquivo existente.

**Aula:** [Abrindo Arquivos com Segurança com open() e with](../../../errors-files-and-modules/03-open-and-with/README.pt-BR.md)

## `open-returns-file`

open(path, "r") retorna um objeto arquivo em vez de retornar imediatamente todo o texto.

**Resposta:** verdadeiro

**Por quê:** Leia o objeto arquivo retornado para obter o texto.

**Aula:** [Abrindo Arquivos com Segurança com open() e with](../../../errors-files-and-modules/03-open-and-with/README.pt-BR.md)

## `csv-quoted-comma`

Uma linha CSV é 17,"North, East". O texto entre aspas é um campo. Qual abordagem preserva os dois campos?

- line.split(',')
- Remover todas as aspas primeiro.
- Separar por espaços em branco.
- Usar csv.reader.

**Resposta:** Usar csv.reader.

**Por quê:** Um parser CSV entende campos entre aspas; split por vírgula não.

**Aula:** [Trabalhando com TXT, CSV e JSON](../../../errors-files-and-modules/04-txt-csv-and-json/README.pt-BR.md)

## `extension-does-not-parse`

Abrir um arquivo chamado profile.json retorna automaticamente um dicionário Python interpretado.

**Resposta:** falso

**Por quê:** A extensão comunica intenção; um parser JSON deve interpretar o conteúdo.

**Aula:** [Trabalhando com TXT, CSV e JSON](../../../errors-files-and-modules/04-txt-csv-and-json/README.pt-BR.md)

## `import-alias-keyword`

Substitua \_\_\_\_ pela palavra-chave que associa o módulo importado ao alias stats. Digite só a palavra-chave.

```python
import statistics ____ stats
result = stats.mean([2, 4])
```

**Resposta:** `as`

**Por quê:** as associa o módulo importado a um nome local explícito.

**Aula:** [Organizando Código com Imports, Módulos e Pacotes](../../../errors-files-and-modules/05-imports-modules-and-packages/README.pt-BR.md)

## `import-initialization-side-effect`

Um módulo reutilizável contém print no nível superior sem proteção. O que pode ocorrer quando ele é importado pela primeira vez em um interpretador novo?

- Código de nível superior nunca executa.
- O print pode executar na inicialização do módulo.
- Todos os corpos de funções executam automaticamente.
- Apenas sintaxe é conferida; nenhum código executa.

**Resposta:** O print pode executar na inicialização do módulo.

**Por quê:** Import inicializa o módulo executando código de nível superior quando necessário; pode imprimir antes de chamada explícita de função.

**Aula:** [Organizando Código com Imports, Módulos e Pacotes](../../../errors-files-and-modules/05-imports-modules-and-packages/README.pt-BR.md)

## `python-source-module`

Um arquivo .py comum contendo definições e instruções pode servir como módulo Python.

**Resposta:** verdadeiro

**Por quê:** Um módulo fonte é um arquivo contendo instruções e definições Python.

**Aula:** [Organizando Código com Imports, Módulos e Pacotes](../../../errors-files-and-modules/05-imports-modules-and-packages/README.pt-BR.md)
