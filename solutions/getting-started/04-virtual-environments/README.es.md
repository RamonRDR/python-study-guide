# Entornos virtuales: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../getting-started/04-virtual-environments/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

Los comandos de abajo son para macOS y Linux. En PowerShell de Windows, usa `.venv\Scripts\python.exe` en lugar de `.venv/bin/python`, y tu comando verificado en lugar de `python3`.

## Solución

```shell
mkdir practice-one practice-two
python3 -m venv practice-one/.venv
python3 -m venv practice-two/.venv
practice-one/.venv/bin/python -c "import sys; print(sys.executable)"
practice-two/.venv/bin/python -c "import sys; print(sys.executable)"
practice-one/.venv/bin/python -m pip --version
```

## Cómo es un buen resultado

- Las dos rutas son diferentes, y cada una contiene el nombre de su propia carpeta.
- La ruta que muestra pip está dentro de `practice-one/.venv`. Si apunta al sistema, usaste otro intérprete.
- Copia `first_program.py` a `practice-one` y ejecútalo con el Python de esa carpeta. La salida es la misma que antes, porque el programa no necesita paquetes.
- Por qué dos entornos: un paquete instalado en uno no aparece en el otro, así que dos proyectos pueden usar versiones diferentes.
