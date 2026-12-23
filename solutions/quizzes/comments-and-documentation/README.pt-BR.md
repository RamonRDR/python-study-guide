# Comentários, Documentação e Código Limpo: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `hash-inside-string`

Um # dentro de uma string Python entre aspas inicia um comentário.

**Resposta:** falso

**Por quê:** Uma cerquilha dentro de uma string faz parte dela; fora de uma string pode iniciar comentário.

**Aula:** [Comentários em Python](../../../comments-and-documentation/01-comments/README.pt-BR.md)

## `docstring-first-statement`

Um literal de string usado como primeira instrução de uma função torna-se sua docstring.

**Resposta:** verdadeiro

**Por quê:** Python reconhece uma docstring por sua posição, não apenas pelas aspas triplas.

**Aula:** [Docstrings em Python](../../../comments-and-documentation/02-docstrings/README.pt-BR.md)

## `docstring-runtime-attribute`

Preencha \_\_\_\_ com o nome exato do atributo que expõe a docstring da função. Digite apenas o nome do atributo.

```python
def ping():
    """Check availability."""
    return True

description = ping.____
```

**Resposta:** `__doc__`

**Por quê:** \_\_doc\_\_ expõe a docstring como string quando presente.

**Aula:** [Docstrings em Python](../../../comments-and-documentation/02-docstrings/README.pt-BR.md)

## `name-with-explicit-unit`

Um valor de timeout é armazenado em milissegundos. Qual nome explicita melhor a unidade?

- timeout
- timeout\_ms
- timeout\_seconds
- number

**Resposta:** timeout\_ms

**Por quê:** timeout\_ms registra significado e representação, reduzindo confusão de unidades.

**Aula:** [Nomes significativos e código autoexplicativo](../../../comments-and-documentation/03-meaningful-names/README.pt-BR.md)

## `task-marker-no-runtime`

Um comentário TODO agenda automaticamente uma tarefa Python durante a execução.

**Resposta:** falso

**Por quê:** TODO é convenção humana/de ferramentas, não comportamento do interpretador.

**Aula:** [Marcadores de tarefas e acompanhamento técnico](../../../comments-and-documentation/04-task-markers/README.pt-BR.md)

## `log-fallback-level`

Um serviço usa dados em cache após falha recuperável e continua com capacidade reduzida. Qual nível de logging melhor se encaixa no guia?

- DEBUG
- INFO
- CRITICAL
- WARNING

**Resposta:** WARNING

**Por quê:** WARNING sinaliza evento que merece atenção quando a execução pode continuar, como fallback.

**Aula:** [Comentários versus Logging em Python](../../../comments-and-documentation/05-comments-vs-logging/README.pt-BR.md)

## `none-check-preserve-zero`

Uma contagem opcional pode ser None ou inteiro não negativo. Zero é válido. Qual teste detecta ausência sem confundi-la com zero?

- if not count:
- if count == 0:
- if count is None:
- if count is not None:

**Resposta:** if count is None:

**Por quê:** Identidade com None testa especificamente a sentinela. Teste de valor-verdade também trata zero como falsy.

**Aula:** [PEP 8 e legibilidade em Python](../../../comments-and-documentation/06-pep8-and-readability/README.pt-BR.md)

## `pep8-guidance-not-syntax`

Omitir as duas linhas em branco recomendadas entre funções válidas no nível do módulo é, por si só, erro de sintaxe Python.

**Resposta:** falso

**Por quê:** A PEP 8 orienta estilo; o interpretador não rejeita esse layout por si só.

**Aula:** [PEP 8 e legibilidade em Python](../../../comments-and-documentation/06-pep8-and-readability/README.pt-BR.md)
