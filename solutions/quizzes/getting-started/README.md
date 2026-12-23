# Getting Started: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `interpreter-purpose`

Which component actually executes Python code?

- Code editor
- Python interpreter
- Terminal
- Package manager

**Answer:** Python interpreter

**Why:** The interpreter executes Python code. An editor helps write files, a terminal provides a place to run commands, and a package manager installs packages.

**Lesson:** [Install Python](../../../getting-started/01-install-python/README.md)

## `editor-replaces-interpreter`

Installing the VS Code Python extension replaces the need for a Python interpreter to run Python programs.

**Answer:** false

**Why:** False. The extension connects editor features to the interpreter; it does not replace the application that executes Python code.

**Lesson:** [Configure VS Code](../../../getting-started/02-configure-vscode/README.md)

## `unclosed-print`

The following complete file is saved and run with Python. Which error category occurs because the closing parenthesis is missing?

```python
print("Ready"
```

- NameError
- SyntaxError
- TypeError
- ValueError

**Answer:** SyntaxError

**Why:** SyntaxError occurs before normal execution because the function call is not syntactically complete. Add the closing parenthesis to make the statement valid.

**Lesson:** [Run your first program](../../../getting-started/03-run-your-first-program/README.md)

## `unsaved-source-edit`

If you edit a saved Python file but do not save the new text, running that file again with the same terminal command still runs its saved contents.

**Answer:** true

**Why:** The terminal command runs the file on disk, not the unsaved editor buffer.

**Lesson:** [Run your first program](../../../getting-started/03-run-your-first-program/README.md)

## `venv-direct-executable`

You can run a project's virtual-environment Python directly by its executable path without activating the environment first.

**Answer:** true

**Why:** Activation changes shell command lookup; the explicit executable path already selects the environment.

**Lesson:** [Virtual Environments](../../../getting-started/04-virtual-environments/README.md)

## `venv-recreate`

You move a project to another machine. Which approach follows the guide's virtual-environment practice?

- Copy .venv alone
- Install into system Python
- Copy source and requirements; recreate .venv
- Commit the generated .venv

**Answer:** Copy source and requirements; recreate .venv

**Why:** Recreate the environment from the appropriate base Python and dependency declaration; generated environments are not portable project source.

**Lesson:** [Virtual Environments](../../../getting-started/04-virtual-environments/README.md)

## `install-declared-requirements`

With the correct virtual-environment interpreter selected, which command installs packages declared in requirements.txt?

- python -m pip freeze
- python -m pip install -r requirements.txt
- python -m pip show requests
- python -m pip check

**Answer:** python -m pip install -r requirements.txt

**Why:** The -r option tells pip install to read the requirements file. freeze lists installed versions; show and check inspect the environment.

**Lesson:** [Packages and Dependency Management](../../../getting-started/05-packages-and-dependencies/README.md)

## `git-inspect-staged`

After staging intended files, which Git command shows the staged diff before committing?

- git diff --cached
- git add
- git init
- git --version

**Answer:** git diff --cached

**Why:** git diff --cached shows the staged changes. Reviewing them before committing helps avoid recording unintended content.

**Lesson:** [Git and Version Control Basics](../../../getting-started/06-git-and-version-control/README.md)
