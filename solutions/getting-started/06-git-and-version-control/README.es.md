# Git y fundamentos del control de versiones: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../getting-started/06-git-and-version-control/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

```shell
git --version
git status --short
git check-ignore .venv
git add .gitignore first_program.py requirements.txt
git diff --cached
git commit -m "feat: add first Python program"

git diff
git add first_program.py
git diff --cached
git commit -m "feat: update greeting"
git log --oneline
git status
```

## Cómo es un buen resultado

- `git check-ignore .venv` muestra `.venv`, y `git status --short` no la lista. Esto confirma que la carpeta está ignorada.
- Cambia el mensaje y guarda el archivo entre el primer commit y `git diff`. La diferencia muestra una línea con `-` y otra con `+`.
- `git log --oneline` lista dos commits, el más nuevo primero, y `git status` dice que no hay nada que registrar.

## Respuestas

1. Un commit registra una instantánea en la carpeta `.git` de tu equipo. Funciona sin internet, y nadie más la ve.
2. Un push envía a otro repositorio commits que ya existen. Sin un commit, no hay nada que enviar.
