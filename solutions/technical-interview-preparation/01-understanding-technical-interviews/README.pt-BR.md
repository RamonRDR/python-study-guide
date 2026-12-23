# Entendendo entrevistas técnicas: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../technical-interview-preparation/01-understanding-technical-interviews/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

Este exercício não tem uma única resposta certa. Use o exemplo e a lista para avaliar a sua.

## Um exemplo

- **Problema e entrada:** "Meu programa recebe uma lista com os minutos estudados por dia e uma meta."
- **Decisão e resultado:** "Usei um laço com um contador, porque uma passagem basta. Ele devolve quantos dias atingiram a meta."
- **Teste e limitação:** "Executei com um valor igual à meta, e ele é contado. Não testei valores negativos: o contrato diz que não ocorrem."
- **Mudança de requisito:** "Agora devolva a maior sequência de dias." O filtro continua, mas o contador volta a zero em cada dia abaixo da meta, e outra variável guarda o maior valor. Os testes precisam de dias seguidos e de dias separados.

## Como avaliar a sua resposta

- Leva dois minutos ou menos, e uma pessoa que nunca viu o código entende o resultado.
- "Executei" e "vi" descrevem evidência. "Acho" e "deve" descrevem uma suposição. Mude qualquer frase que misture as duas.
- Você disse o efeito da mudança no contrato, no código e nos testes, e não só no código.
