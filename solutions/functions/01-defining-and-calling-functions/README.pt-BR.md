# Definindo e Chamando Funções: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../functions/01-defining-and-calling-functions/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_banner.py](study_banner.py).

```python
def show_study_banner():
    print("==========")
    print("STUDY TIME")
    print("==========")


print("Before")
show_study_banner()
print("After")
show_study_banner()
```

### Saída

```text
Before
==========
STUDY TIME
==========
After
==========
STUDY TIME
==========
```

## Respostas

1. A linha `def show_study_banner():` e as três linhas recuadas dela.
2. As duas linhas `show_study_banner()`, com parênteses e sem recuo.
3. Uma vez.
4. Duas vezes.
5. Porque cada chamada executa o corpo inteiro de novo.
6. Só `Before` e `After` aparecem. O Python ainda cria a função, mas ninguém executa o corpo dela.
7. Nada é executado e não há erro: o nome sozinho só se refere à função.
8. A instrução `def`, as duas chamadas a `print()` fora da função e as duas chamadas à função.
9. As três chamadas a `print()` com recuo.
