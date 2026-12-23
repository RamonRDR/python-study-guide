# Fluxo profissional de Python: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../manual-programming-practices/04-professional-workflow/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Um exemplo da descrição da mudança

- **Título:** `feat: calculate remaining reading pages`.
- **Objetivo:** mostrar quantas páginas faltam em um livro. Implementa R1 a R4 de `specification.md`.
- **Resumo:** uma função pura que confere tipos, confere intervalos e subtrai. O ADR explica por que ela não pergunta nem imprime nada.
- **Evidência:** o comando exato e o resultado que você viu, por exemplo `python -m unittest discover -s . -p 'test_*.py' -v`, 7 testes, OK. AC1 a AC5 têm um teste.
- **Limitações:** só um livro por vez, e executado só no seu sistema. Se o CI não foi executado, escreva que não foi.
- **Fora do escopo:** porcentagens, um banco de dados e uma interface.

## O que a revisão deve encontrar

- Cada requisito tem código e um teste, e não há código sem requisito.
- `git diff main...HEAD` mostra só os arquivos desta mudança, sem `.venv`, caches, segredos ou dados pessoais.
- As mensagens das exceções dizem o que é aceito, e os nomes combinam com a especificação.

## Se você fez a prática opcional

- O pull request mostra uma verificação concluída do workflow. Quebre um teste de propósito, envie e veja a verificação falhar: isso prova que o CI executa mesmo os testes. Depois desfaça com um novo commit.
- O merge acontece depois da revisão e da aprovação, não logo depois da verificação verde.
