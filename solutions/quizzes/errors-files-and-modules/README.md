# Errors, Files, and Modules: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `catch-invalid-integer`

Which exception should the handler catch for int("oak")?

- TypeError
- ValueError
- NameError
- IndexError

**Answer:** ValueError

**Why:** The input is text of an invalid numeric value, so int raises ValueError.

**Lesson:** [Handling Exceptions with try, except, else, and finally](../../../errors-files-and-modules/01-try-except-else-finally/README.md)

## `finally-propagates-unhandled`

A try block raises ZeroDivisionError. No handler matches it, and finally completes normally. What happens?

- The exception is silently swallowed.
- Cleanup is skipped.
- Cleanup runs, then the exception propagates.
- The try block restarts.

**Answer:** Cleanup runs, then the exception propagates.

**Why:** Cleanup runs, then the unhandled exception propagates. finally is not itself an exception handler.

**Lesson:** [Handling Exceptions with try, except, else, and finally](../../../errors-files-and-modules/01-try-except-else-finally/README.md)

## `try-else-success-only`

The else clause of a try statement runs when its try block finishes normally, without an exception or early control-flow exit.

**Answer:** true

**Why:** else represents normal completion of the protected block, not successful handling of an exception.

**Lesson:** [Handling Exceptions with try, except, else, and finally](../../../errors-files-and-modules/01-try-except-else-finally/README.md)

## `raise-keyword`

Fill \_\_\_\_ with the keyword that explicitly throws the exception. Enter only the keyword.

```python
____ ValueError("invalid quantity")
```

**Answer:** `raise`

**Why:** raise transfers control by raising the specified exception instance.

**Lesson:** [Raising and Custom Exceptions](../../../errors-files-and-modules/02-raise-and-custom-exceptions/README.md)

## `value-error-contract`

A percentage accepts integers from 0 to 100; the caller supplies integer 140. Which built-in exception best expresses the violated value contract?

- ValueError
- TypeError
- KeyError
- ImportError

**Answer:** ValueError

**Why:** The type is acceptable, but the specific value is invalid for the contract: ValueError.

**Lesson:** [Raising and Custom Exceptions](../../../errors-files-and-modules/02-raise-and-custom-exceptions/README.md)

## `append-preserve-existing-file`

You must add a line to an existing text file without replacing its contents. Which open mode fits?

- r
- w
- a
- x

**Answer:** a

**Why:** Mode a appends new writes at the end, unlike w which truncates an existing file.

**Lesson:** [Opening Files Safely with open() and with](../../../errors-files-and-modules/03-open-and-with/README.md)

## `open-returns-file`

open(path, "r") returns a file object rather than immediately returning the whole text.

**Answer:** true

**Why:** Read from the returned file object to obtain the text.

**Lesson:** [Opening Files Safely with open() and with](../../../errors-files-and-modules/03-open-and-with/README.md)

## `csv-quoted-comma`

A CSV row is 17,"North, East". The quoted text is one field. Which approach preserves the two fields?

- line.split(',')
- Remove all quotation marks first.
- Split on whitespace.
- Use csv.reader.

**Answer:** Use csv.reader.

**Why:** A CSV parser understands quoted fields; split on commas does not.

**Lesson:** [Working with TXT, CSV, and JSON](../../../errors-files-and-modules/04-txt-csv-and-json/README.md)

## `extension-does-not-parse`

Opening a file named profile.json automatically returns a parsed Python dictionary.

**Answer:** false

**Why:** The extension communicates intent; a JSON parser must interpret its contents.

**Lesson:** [Working with TXT, CSV, and JSON](../../../errors-files-and-modules/04-txt-csv-and-json/README.md)

## `import-alias-keyword`

Replace \_\_\_\_ with the keyword that binds the imported module to the alias stats. Enter just the keyword.

```python
import statistics ____ stats
result = stats.mean([2, 4])
```

**Answer:** `as`

**Why:** as binds the imported module under an explicit local name.

**Lesson:** [Organizing Code with Imports, Modules, and Packages](../../../errors-files-and-modules/05-imports-modules-and-packages/README.md)

## `import-initialization-side-effect`

A reusable module contains an unguarded top-level print. What can happen when it is imported for the first time in a fresh interpreter?

- Top-level code never runs.
- The print can run during module initialization.
- All function bodies run automatically.
- Only syntax is checked; no code runs.

**Answer:** The print can run during module initialization.

**Why:** Import initializes the module by executing top-level code when needed; it can print before any explicit function call.

**Lesson:** [Organizing Code with Imports, Modules, and Packages](../../../errors-files-and-modules/05-imports-modules-and-packages/README.md)

## `python-source-module`

An ordinary .py file containing definitions and statements can serve as a Python module.

**Answer:** true

**Why:** A source module is a file containing Python statements and definitions.

**Lesson:** [Organizing Code with Imports, Modules, and Packages](../../../errors-files-and-modules/05-imports-modules-and-packages/README.md)
