# Conjuntos y Valores Únicos: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../collections/05-sets-and-unique-values/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [skill_groups.py](skill_groups.py).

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

### Salida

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

## Por qué funciona

- El programa compara conjuntos en lugar de imprimirlos, porque un conjunto no tiene un orden garantizado.
- La diferencia depende del lado: `backend - automation` no es `automation - backend`. Las otras tres operaciones dan el mismo resultado en los dos sentidos.
- Los resultados se crearon antes de `add()` y `discard()`, así que no cambian después.
- `discard()` no hace nada cuando el elemento no existe. `remove()` lanzaría `KeyError`.
