# Programação manual e depuração: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../manual-programming-practices/01-manual-coding-and-debugging/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [practice.py](practice.py).

```python
def remaining_pages(total_pages, pages_read):
    return total_pages - pages_read


print(remaining_pages(20, 7))
print(remaining_pages(0, 0))
print(remaining_pages(20, 0))
print(remaining_pages(20, 20))
```

### Saída

```text
13
0
20
0
```

## Por que funciona

- O único defeito era o operador: `+` no lugar de `-`. O caso (20, 0) dá 20 com os dois operadores, então sozinho não revelaria o defeito. O caso (20, 20) revela.

## Respostas

1. **Previsões:** 0, 20 e 0.
2. **Perguntas para anotar:** O que deve acontecer quando as páginas lidas passam do total? Um número negativo é um erro? `"20"`, `7.0` e `True` são aceitos? Hoje a função devolve -1 para (20, 21) sem aviso. A próxima aula decide.
3. **Erro de sintaxe:** um arquivo só com `print("hello"` mostra `SyntaxError: '(' was never closed`. Acrescente o último parêntese e execute de novo.
4. **Os três erros:** com um erro de sintaxe, o Python não consegue ler o arquivo e não executa nenhuma linha. Com um erro de execução, o programa começa e para em uma linha, com um traceback. Com um erro de lógica, o programa termina normalmente e a resposta está errada, então só a comparação com o valor esperado o revela.
