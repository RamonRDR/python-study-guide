# Desenvolvimento orientado por testes: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../manual-programming-practices/03-test-driven-development/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

O código completo está na aula: [implementação](../../../manual-programming-practices/03-test-driven-development/examples/reading_progress.py) e [testes](../../../manual-programming-practices/03-test-driven-development/examples/test_reading_progress.py). Esta página tem o ciclo para anotar e as respostas.

## Um exemplo do registro

1. **Vermelho:** `(20, 7)` para com `NotImplementedError`. **Verde:** `return total_pages - pages_read`.
2. **Já verde:** `(20, 0)`, `(20, 20)` e `(0, 0)` passam sem mudança. Eles ficam como proteção.
3. **Vermelho:** `(20, 21)` devolve -1 e nenhuma exceção aparece. **Verde:** a verificação do intervalo com `ValueError`.
4. **Vermelho:** `(True, 0)` devolve 1. **Verde:** a verificação do tipo exato, antes da verificação do intervalo.
5. **Refatoração:** agrupe os casos de limite com `subTest()` e execute tudo de novo.

## O que cada defeito faz falhar

- **`+` no lugar de `-`:** `test_normal`, `test_boundaries` e `test_no_terminal_output`, que também confere o resultado.
- **Sem a verificação de tipo:** `test_invalid_types`, `test_type_error_precedes_value_error` e `test_reject_int_subclass`.
- **Sem a verificação do intervalo:** só `test_invalid_ranges`.

## Respostas

1. Os testes conferem os exemplos que alguém escolheu. Uma entrada em que ninguém pensou ainda pode falhar, o próprio requisito pode estar errado, e um código confuso pode passar em tudo. Por isso a revisão e a especificação continuam necessárias.
