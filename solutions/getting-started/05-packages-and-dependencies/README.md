# Packages and Dependency Management: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../getting-started/05-packages-and-dependencies/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

The commands below are for macOS and Linux, inside the practice folder. In Windows PowerShell, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`.

## Solution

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

## What a good result looks like

- `pip check` reports no broken requirements.
- `requirements.txt` has `requests` and also the packages that it needs, such as `urllib3`, each one with `==` and a version.
- The last command, in the second folder, shows the same version that `pip show` showed in the first.

## Answers

1. The source and `requirements.txt` are small, written or reviewed by you, and enough to create everything else. `.venv` has thousands of generated files, with paths and programs of one computer, so it does not work on another and can be created again at any time.
