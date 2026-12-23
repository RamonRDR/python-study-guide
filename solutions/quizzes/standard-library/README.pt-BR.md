# Biblioteca Padrão: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `relative-path-working-directory`

Um caminho relativo é sempre interpretado em relação ao arquivo fonte .py, independentemente do diretório de trabalho do processo.

**Resposta:** falso

**Por quê:** Caminhos relativos normalmente usam o diretório de trabalho atual, que pode diferir do diretório do script.

**Aula:** [Trabalhando com Caminhos do Sistema de Arquivos Usando pathlib](../../../standard-library/01-pathlib/README.pt-BR.md)

## `timedelta-duration`

Qual tipo de datetime representa uma duração de dois dias e três horas, e não uma data do calendário?

- date
- timedelta
- datetime
- time

**Resposta:** timedelta

**Por quê:** timedelta representa uma duração e permite aritmética de datas/datetimes.

**Aula:** [Trabalhando com Datas e Cálculos de Tempo Usando datetime](../../../standard-library/02-datetime/README.pt-BR.md)

## `json-dumps-text-not-bytes`

Preencha \_\_\_\_ com a função de json que serializa um dicionário Python para string, sem abrir arquivo. Digite apenas o nome da função.

```python
import json
text = json.____({"count": 2})
```

**Resposta:** `dumps`

**Por quê:** dumps retorna str; converter para bytes requer etapa separada de codificação.

**Aula:** [Controlando Contratos de Serialização e Decodificação JSON](../../../standard-library/03-json/README.pt-BR.md)

## `csv-convert-before-validation`

Um csv.reader comum fornece o campo "007". Ele é um identificador de produto cujos zeros à esquerda importam. O que a aplicação deve fazer?

- Converter para int.
- Converter para float.
- Manter a string e validá-la.
- Converter para bool.

**Resposta:** Manter a string e validá-la.

**Por quê:** O reader fornece texto por padrão; preserve como string e valide o contrato do identificador.

**Aula:** [Controlando Dialetos CSV e Contratos de Texto Tabular](../../../standard-library/04-csv/README.pt-BR.md)

## `logging-handler-threshold`

Um logger aceita INFO e superiores; seu único handler aceita WARNING e superiores. O que ocorre com evento INFO sem outro roteamento ou filtros?

- O handler o emite.
- Ele vira WARNING.
- O logger o rejeita antes de criar registro.
- O logger o aceita, mas o handler o rejeita.

**Resposta:** O logger o aceita, mas o handler o rejeita.

**Por quê:** O logger pode criar o registro INFO, mas o handler o rejeita por seu limite.

**Aula:** [Projetando Pipelines de Logging e Contratos de Contexto em Runtime](../../../standard-library/05-logging/README.pt-BR.md)

## `counter-tally-purpose`

Counter foi projetado para associar elementos hasheáveis às suas contagens de ocorrências.

**Resposta:** verdadeiro

**Por quê:** Counter é uma subclasse de dicionário especializada em contagens.

**Aula:** [Contêineres Especializados e Contratos de Coleções](../../../standard-library/06-collections/README.pt-BR.md)

## `chain-one-level`

Preencha \_\_\_\_ com o método de chain que achata um nível do iterável de listas de forma lazy. Digite só o nome do método.

```python
from itertools import chain
pages = [[2, 3], [], [4]]
items = list(chain.____(pages))
```

**Resposta:** `from_iterable`

**Por quê:** chain.from\_iterable solicita cada iterável interno e produz seus itens; não achata recursivamente profundidade arbitrária.

**Aula:** [Projetando Pipelines Lazy de Iteradores com itertools](../../../standard-library/07-itertools/README.pt-BR.md)

## `decimal-exact-input-boundary`

Um valor contábil chega como texto exato "0.1". Qual conversão preserva o valor decimal pretendido sem introduzir antes a representação binária float?

- Decimal(float(text))
- Decimal.from\_float(float(text))
- Decimal(text)
- float(text)

**Resposta:** Decimal(text)

**Por quê:** Decimal a partir do texto original representa um décimo diretamente; Decimal(float(text)) e from\_float preservam o valor float binário já arredondado.

**Aula:** [Projetando Contratos de Precisão e Arredondamento Decimal](../../../standard-library/08-decimal/README.pt-BR.md)

## `decimal-float-arithmetic-error`

Qual exceção esta soma numérica mista gera?

```python
from decimal import Decimal
amount = Decimal("2.10") + 0.5
```

- ValueError
- TypeError
- ZeroDivisionError
- OverflowError

**Resposta:** TypeError

**Por quê:** Decimal normalmente não suporta aritmética comum com float; esta soma gera TypeError.

**Aula:** [Projetando Contratos de Precisão e Arredondamento Decimal](../../../standard-library/08-decimal/README.pt-BR.md)

## `os-getcwd-process-state`

os.getcwd() informa o diretório de trabalho atual do processo.

**Resposta:** verdadeiro

**Por quê:** O diretório de trabalho é estado do processo e fornece o contexto usual para caminhos relativos.

**Aula:** [Projetando Operações de Sistema Operacional e Arquivos com os e shutil](../../../standard-library/09-os-shutil/README.pt-BR.md)
