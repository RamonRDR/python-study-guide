# Valores de Retorno: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../functions/03-return-values/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [temperature_category.py](temperature_category.py).

```python
def classify_temperature(temperature):
    if temperature >= 30:
        return "hot"
    if temperature >= 18:
        return "mild"
    return "cold"


first_category = classify_temperature(34)
second_category = classify_temperature(22)
third_category = classify_temperature(10)

print(first_category)
print(second_category)
print(third_category)
```

### Saída

```text
hot
mild
cold
```

## Por que funciona

- `return` encerra a função, então o segundo `if` só é executado para valores abaixo de 30. Ele não precisa repetir `temperature < 30`.
- A ordem importa. Com o teste de 18 primeiro, o valor 34 seria classificado como mild.
- A função devolve e não imprime. Quem chama guarda cada resultado e decide o que fazer com ele.
- Teste também os limites: 30 é hot, 18 é mild e 17.9 é cold.
