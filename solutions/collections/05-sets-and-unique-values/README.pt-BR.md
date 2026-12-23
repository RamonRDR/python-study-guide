# Conjuntos e Valores Únicos: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../collections/05-sets-and-unique-values/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [skill_groups.py](skill_groups.py).

```python
backend = {"python", "sql", "git"}
automation = {"python", "testing", "git"}

print("Backend count:", len(backend))
print("Automation count:", len(automation))
print("Python in backend:", "python" in backend)
print("Python in automation:", "python" in automation)

shared = backend & automation
backend_only = backend - automation
automation_only = automation - backend
combined = backend | automation
exclusive = backend ^ automation

print("Shared correct:", shared == {"python", "git"})
print("Backend-only correct:", backend_only == {"sql"})
print("Automation-only correct:", automation_only == {"testing"})
print("Exclusive correct:", exclusive == {"sql", "testing"})
print("Combined count:", len(combined))

backend.add("apis")
automation.discard("testing")
print("APIs in backend:", "apis" in backend)
print("Testing in automation:", "testing" in automation)

backend_copy = backend.copy()
backend_copy.add("linux")
print("Linux in original:", "linux" in backend)
print("Linux in copy:", "linux" in backend_copy)
```

### Saída

```text
Backend count: 3
Automation count: 3
Python in backend: True
Python in automation: True
Shared correct: True
Backend-only correct: True
Automation-only correct: True
Exclusive correct: True
Combined count: 4
APIs in backend: True
Testing in automation: False
Linux in original: False
Linux in copy: True
```

## Por que funciona

- O programa compara conjuntos em vez de imprimi-los, porque um conjunto não tem ordem garantida.
- A diferença depende do lado: `backend - automation` não é `automation - backend`. As outras três operações dão o mesmo resultado nos dois sentidos.
- Os resultados foram criados antes de `add()` e `discard()`, então não mudam depois.
- `discard()` não faz nada quando o elemento não existe. `remove()` geraria `KeyError`.
