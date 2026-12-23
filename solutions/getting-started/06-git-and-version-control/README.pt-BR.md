# Git e fundamentos do controle de versão: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../getting-started/06-git-and-version-control/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

```shell
git --version
git status --short
git check-ignore .venv
git add .gitignore first_program.py requirements.txt
git diff --cached
git commit -m "feat: add first Python program"

git diff
git add first_program.py
git diff --cached
git commit -m "feat: update greeting"
git log --oneline
git status
```

## Como é um bom resultado

- `git check-ignore .venv` mostra `.venv`, e `git status --short` não a lista. Isso confirma que a pasta está ignorada.
- Mude a mensagem e salve o arquivo entre o primeiro commit e `git diff`. A diferença mostra uma linha com `-` e uma com `+`.
- `git log --oneline` lista dois commits, o mais novo primeiro, e `git status` diz que não há nada para gravar.

## Respostas

1. Um commit registra uma fotografia do projeto na pasta `.git` do seu computador. Funciona sem internet, e ninguém mais a vê.
2. Um push envia commits que já existem para outro repositório. Sem um commit, não há o que enviar.
