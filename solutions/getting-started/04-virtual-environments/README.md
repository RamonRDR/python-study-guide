# Virtual Environments: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../getting-started/04-virtual-environments/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

The commands below are for macOS and Linux. In Windows PowerShell, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`, and your verified command in place of `python3`.

## Solution

```shell
mkdir practice-one practice-two
python3 -m venv practice-one/.venv
python3 -m venv practice-two/.venv
practice-one/.venv/bin/python -c "import sys; print(sys.executable)"
practice-two/.venv/bin/python -c "import sys; print(sys.executable)"
practice-one/.venv/bin/python -m pip --version
```

## What a good result looks like

- The two paths are different, and each one contains the name of its own folder.
- The path that pip shows is inside `practice-one/.venv`. If it points to the system, you used another interpreter.
- Copy `first_program.py` to `practice-one` and execute it with the Python of that folder. The output is the same as before, because the program needs no package.
- Why two environments: a package installed in one does not appear in the other, so two projects can use different versions.
