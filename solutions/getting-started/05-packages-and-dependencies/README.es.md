# Paquetes y gestión de dependencias: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../getting-started/05-packages-and-dependencies/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

Los comandos de abajo son para macOS y Linux, dentro de la carpeta de práctica. En PowerShell de Windows, usa `.venv\Scripts\python.exe` en lugar de `.venv/bin/python`.

## Solución

```shell
.venv/bin/python -m pip --version
.venv/bin/python -m pip install requests
.venv/bin/python -m pip show requests
.venv/bin/python -m pip check
.venv/bin/python -m pip freeze > requirements.txt

mkdir ../practice-copy
cp requirements.txt ../practice-copy/
cd ../practice-copy
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -c "import requests; print(requests.__version__)"
```

## Cómo es un buen resultado

- `pip check` informa de que no hay requisitos rotos.
- `requirements.txt` tiene `requests` y también los paquetes que necesita, como `urllib3`, cada uno con `==` y una versión.
- El último comando, en la segunda carpeta, muestra la misma versión que `pip show` mostró en la primera.

## Respuestas

1. El código y `requirements.txt` son pequeños, escritos o revisados por ti, y bastan para crear todo lo demás. `.venv` tiene miles de archivos generados, con rutas y programas de un equipo, así que no funciona en otro y puede crearse de nuevo en cualquier momento.
