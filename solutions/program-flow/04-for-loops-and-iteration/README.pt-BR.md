# Loops `for` e Iteração: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../program-flow/04-for-loops-and-iteration/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [long_sessions.py](long_sessions.py).

```python
study_minutes = [25, 40, 15, 50]
long_sessions = []

for minutes in study_minutes:
    if minutes >= 30:
        long_sessions.append(minutes)

print(long_sessions)
print(len(long_sessions))
```

### Saída · long_sessions.py

```text
[40, 50]
2
```

Arquivo: [course_loop.py](course_loop.py).

```python
course = {
    "title": "Python",
    "phase": 4,
    "chapter": 4,
}

for key in course:
    print(key)

for key, value in course.items():
    print(key, value)
```

### Saída · course_loop.py

```text
title
phase
chapter
title Python
phase 4
chapter 4
```

## Respostas

1. O iterável é a lista `study_minutes`.
2. O alvo do laço é `minutes`, que recebe um item em cada iteração.
3. Quatro, uma para cada item.
4. O corpo começa quatro vezes, mas a condição só é verdadeira para 40 e 50. Para 25 e 15, o Python pula o `append()`.
