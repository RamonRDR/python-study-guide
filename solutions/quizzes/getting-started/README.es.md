# Primeros pasos: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `interpreter-purpose`

¿Qué componente ejecuta realmente el código Python?

- Editor de código
- Intérprete de Python
- Terminal
- Gestor de paquetes

**Respuesta:** Intérprete de Python

**Por qué:** El intérprete ejecuta código Python. Un editor ayuda a escribir archivos, una terminal permite ejecutar comandos y un gestor de paquetes instala paquetes.

**Lección:** [Instalar Python](../../../getting-started/01-install-python/README.es.md)

## `editor-replaces-interpreter`

Instalar la extensión Python de VS Code sustituye la necesidad de un intérprete de Python para ejecutar programas Python.

**Respuesta:** falso

**Por qué:** Falso. La extensión conecta funciones del editor con el intérprete; no sustituye la aplicación que ejecuta código Python.

**Lección:** [Configurar VS Code](../../../getting-started/02-configure-vscode/README.es.md)

## `unclosed-print`

El siguiente archivo completo se guarda y ejecuta con Python. ¿Qué categoría de error ocurre porque falta el paréntesis de cierre?

```python
print("Ready"
```

- NameError
- SyntaxError
- TypeError
- ValueError

**Respuesta:** SyntaxError

**Por qué:** SyntaxError ocurre antes de la ejecución normal porque la llamada no está sintácticamente completa. Añade el paréntesis de cierre para que la instrucción sea válida.

**Lección:** [Ejecutar tu primer programa](../../../getting-started/03-run-your-first-program/README.es.md)

## `unsaved-source-edit`

Si editas un archivo Python guardado, pero no guardas el nuevo texto, volver a ejecutar ese archivo con el mismo comando de terminal sigue ejecutando el contenido guardado.

**Respuesta:** verdadero

**Por qué:** El comando de terminal ejecuta el archivo en disco, no el contenido sin guardar del editor.

**Lección:** [Ejecutar tu primer programa](../../../getting-started/03-run-your-first-program/README.es.md)

## `venv-direct-executable`

Puedes ejecutar directamente el Python del entorno virtual de un proyecto por la ruta de su ejecutable sin activar primero el entorno.

**Respuesta:** verdadero

**Por qué:** La activación cambia la búsqueda de comandos del shell; la ruta explícita del ejecutable ya selecciona el entorno.

**Lección:** [Entornos virtuales](../../../getting-started/04-virtual-environments/README.es.md)

## `venv-recreate`

Trasladas un proyecto a otra máquina. ¿Qué enfoque sigue la práctica de entornos virtuales de la guía?

- Copiar solo .venv
- Instalar en el Python del sistema
- Copiar código y requirements; recrear .venv
- Versionar la .venv generada

**Respuesta:** Copiar código y requirements; recrear .venv

**Por qué:** Recrea el entorno con el Python base adecuado y la declaración de dependencias; los entornos generados no son código fuente portátil del proyecto.

**Lección:** [Entornos virtuales](../../../getting-started/04-virtual-environments/README.es.md)

## `install-declared-requirements`

Con el intérprete correcto del entorno virtual seleccionado, ¿qué comando instala los paquetes declarados en requirements.txt?

- python -m pip freeze
- python -m pip install -r requirements.txt
- python -m pip show requests
- python -m pip check

**Respuesta:** python -m pip install -r requirements.txt

**Por qué:** La opción -r indica a pip install que lea el archivo de requisitos. freeze lista versiones instaladas; show y check inspeccionan el entorno.

**Lección:** [Paquetes y gestión de dependencias](../../../getting-started/05-packages-and-dependencies/README.es.md)

## `git-inspect-staged`

Tras preparar los archivos deseados, ¿qué comando Git muestra el diff preparado antes del commit?

- git diff --cached
- git add
- git init
- git --version

**Respuesta:** git diff --cached

**Por qué:** git diff --cached muestra los cambios preparados. Revisarlos antes del commit ayuda a evitar registrar contenido no deseado.

**Lección:** [Git y fundamentos del control de versiones](../../../getting-started/06-git-and-version-control/README.es.md)
