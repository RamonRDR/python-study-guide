# `range()`, `enumerate()` e `zip()`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../program-flow/05-range-enumerate-and-zip/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_schedule.py](study_schedule.py).

```python
topics = ["strings", "collections", "flow"]
minutes = [20, 35, 30]

for number, (topic, duration) in enumerate(zip(topics, minutes, strict=True), start=1):
    print(f"{number}. {topic} - {duration} min")

for remaining in range(3, 0, -1):
    print(remaining)
print("Start")
```

### Saída

```text
1. strings - 20 min
2. collections - 35 min
3. flow - 30 min
3
2
1
Start
```

## Por que funciona

- `zip()` cria pares e `enumerate()` acrescenta um número a cada par, então o alvo tem a forma `number, (topic, duration)`. Os parênteses são necessários.
- Com `strict=True`, listas de tamanhos diferentes geram `ValueError`. Sem isso, o item a mais sumiria sem aviso.
- `range(3, 0, -1)` para antes de 0. `Start` fica fora do laço, então aparece uma vez.
