# Git and Version Control Basics: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../getting-started/06-git-and-version-control/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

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

## What a good result looks like

- `git check-ignore .venv` prints `.venv`, and `git status --short` does not list it. This confirms that the folder is ignored.
- Change the message and save the file between the first commit and `git diff`. The difference shows one line with `-` and one with `+`.
- `git log --oneline` lists two commits, the newest first, and `git status` says that there is nothing to commit.

## Answers

1. A commit records a snapshot in the `.git` folder of your computer. It works without internet, and nobody else sees it.
2. A push sends commits that already exist to another repository. Without a commit, there is nothing to send.
