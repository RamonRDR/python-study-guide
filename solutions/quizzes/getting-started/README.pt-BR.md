# Primeiros passos: respostas dos quizzes

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responda a cada pergunta antes de ler a linha da resposta. As perguntas vêm do [banco de quizzes](../../../quizzes/README.pt-BR.md).

## `interpreter-purpose`

Qual componente efetivamente executa código Python?

- Editor de código
- Interpretador Python
- Terminal
- Gerenciador de pacotes

**Resposta:** Interpretador Python

**Por quê:** O interpretador executa código Python. O editor ajuda a escrever arquivos, o terminal oferece um local para executar comandos e o gerenciador de pacotes instala pacotes.

**Aula:** [Instalar o Python](../../../getting-started/01-install-python/README.pt-BR.md)

## `editor-replaces-interpreter`

Instalar a extensão Python do VS Code substitui a necessidade de um interpretador Python para executar programas Python.

**Resposta:** falso

**Por quê:** Falso. A extensão conecta recursos do editor ao interpretador; não substitui o aplicativo que executa código Python.

**Aula:** [Configurar o VS Code](../../../getting-started/02-configure-vscode/README.pt-BR.md)

## `unclosed-print`

O arquivo completo abaixo é salvo e executado com Python. Qual categoria de erro ocorre porque falta o parêntese de fechamento?

```python
print("Ready"
```

- NameError
- SyntaxError
- TypeError
- ValueError

**Resposta:** SyntaxError

**Por quê:** SyntaxError ocorre antes da execução normal porque a chamada não está sintaticamente completa. Adicione o parêntese de fechamento para tornar a instrução válida.

**Aula:** [Executar seu primeiro programa](../../../getting-started/03-run-your-first-program/README.pt-BR.md)

## `unsaved-source-edit`

Se você editar um arquivo Python salvo, mas não salvar o novo texto, executar esse arquivo novamente com o mesmo comando do terminal ainda executa o conteúdo salvo.

**Resposta:** verdadeiro

**Por quê:** O comando do terminal executa o arquivo no disco, não o conteúdo não salvo do editor.

**Aula:** [Executar seu primeiro programa](../../../getting-started/03-run-your-first-program/README.pt-BR.md)

## `venv-direct-executable`

Você pode executar diretamente o Python do ambiente virtual de um projeto pelo caminho de seu executável sem ativar o ambiente antes.

**Resposta:** verdadeiro

**Por quê:** A ativação muda a busca de comandos no shell; o caminho explícito do executável já seleciona o ambiente.

**Aula:** [Ambientes virtuais](../../../getting-started/04-virtual-environments/README.pt-BR.md)

## `venv-recreate`

Você move um projeto para outra máquina. Qual abordagem segue a prática de ambientes virtuais do guia?

- Copiar somente .venv
- Instalar no Python do sistema
- Copiar código e requirements; recriar .venv
- Versionar a .venv gerada

**Resposta:** Copiar código e requirements; recriar .venv

**Por quê:** Recrie o ambiente com o Python base apropriado e a declaração de dependências; ambientes gerados não são código-fonte portátil do projeto.

**Aula:** [Ambientes virtuais](../../../getting-started/04-virtual-environments/README.pt-BR.md)

## `install-declared-requirements`

Com o interpretador correto do ambiente virtual selecionado, qual comando instala os pacotes declarados em requirements.txt?

- python -m pip freeze
- python -m pip install -r requirements.txt
- python -m pip show requests
- python -m pip check

**Resposta:** python -m pip install -r requirements.txt

**Por quê:** A opção -r informa a pip install que deve ler o arquivo de requisitos. freeze lista versões instaladas; show e check inspecionam o ambiente.

**Aula:** [Pacotes e gerenciamento de dependências](../../../getting-started/05-packages-and-dependencies/README.pt-BR.md)

## `git-inspect-staged`

Depois de preparar os arquivos desejados, qual comando Git mostra o diff preparado antes do commit?

- git diff --cached
- git add
- git init
- git --version

**Resposta:** git diff --cached

**Por quê:** git diff --cached mostra as alterações preparadas. Revisá-las antes do commit ajuda a evitar registrar conteúdo indesejado.

**Aula:** [Git e fundamentos do controle de versão](../../../getting-started/06-git-and-version-control/README.pt-BR.md)
