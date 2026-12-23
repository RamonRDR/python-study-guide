# Standard Library: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `relative-path-working-directory`

A relative path is always interpreted relative to the source .py file, regardless of the process's working directory.

**Answer:** false

**Why:** Relative filesystem paths normally use the current working directory, which can differ from the script's directory.

**Lesson:** [Working with Filesystem Paths Using pathlib](../../../standard-library/01-pathlib/README.md)

## `timedelta-duration`

Which datetime type represents a duration of two days and three hours rather than a calendar date?

- date
- timedelta
- datetime
- time

**Answer:** timedelta

**Why:** timedelta represents a duration and supports date/datetime arithmetic.

**Lesson:** [Working with Dates and Time Calculations Using datetime](../../../standard-library/02-datetime/README.md)

## `json-dumps-text-not-bytes`

Fill \_\_\_\_ with the json function that serializes a Python dictionary to a string, without opening a file. Enter only the function name.

```python
import json
text = json.____({"count": 2})
```

**Answer:** `dumps`

**Why:** dumps returns a str; converting to bytes requires a separate encoding step.

**Lesson:** [Controlling JSON Serialization and Decoding Contracts](../../../standard-library/03-json/README.md)

## `csv-convert-before-validation`

An ordinary csv.reader yields the field "007". The field is a product identifier whose leading zeroes matter. What should the application do?

- Convert it to int.
- Convert it to float.
- Keep the string and validate it.
- Convert it to bool.

**Answer:** Keep the string and validate it.

**Why:** The reader yields text by default; preserve it as a string and validate the identifier contract.

**Lesson:** [Controlling CSV Dialects and Tabular Text Contracts](../../../standard-library/04-csv/README.md)

## `logging-handler-threshold`

A logger accepts INFO and above; its only handler accepts WARNING and above. What happens to an INFO event when no other routing or filters apply?

- The handler emits it.
- It becomes WARNING.
- The logger rejects it before creating a record.
- The logger accepts it, but the handler rejects it.

**Answer:** The logger accepts it, but the handler rejects it.

**Why:** The logger can create the INFO record, but the handler rejects it because of its threshold.

**Lesson:** [Engineering Logging Pipelines and Runtime Context Contracts](../../../standard-library/05-logging/README.md)

## `counter-tally-purpose`

Counter is designed to associate hashable elements with their occurrence counts.

**Answer:** true

**Why:** Counter is a dictionary subclass specialized for tallies.

**Lesson:** [Specialized Containers and Collection Contracts](../../../standard-library/06-collections/README.md)

## `chain-one-level`

Fill \_\_\_\_ with the chain method that lazily flattens one level of the iterable of lists. Enter only its method name.

```python
from itertools import chain
pages = [[2, 3], [], [4]]
items = list(chain.____(pages))
```

**Answer:** `from_iterable`

**Why:** chain.from\_iterable requests each inner iterable and yields its items; it does not recursively flatten arbitrary depth.

**Lesson:** [Engineering Lazy Iterator Pipelines with itertools](../../../standard-library/07-itertools/README.md)

## `decimal-exact-input-boundary`

An accounting amount arrives as the exact text "0.1". Which conversion preserves the intended decimal value without first introducing binary float representation?

- Decimal(float(text))
- Decimal.from\_float(float(text))
- Decimal(text)
- float(text)

**Answer:** Decimal(text)

**Why:** Decimal from the original text represents one tenth directly; Decimal(float(text)) and from\_float preserve the already rounded binary float value.

**Lesson:** [Engineering Decimal Precision and Rounding Contracts](../../../standard-library/08-decimal/README.md)

## `decimal-float-arithmetic-error`

Which exception is raised by this mixed numeric addition?

```python
from decimal import Decimal
amount = Decimal("2.10") + 0.5
```

- ValueError
- TypeError
- ZeroDivisionError
- OverflowError

**Answer:** TypeError

**Why:** Decimal does not generally support ordinary arithmetic with float; this addition raises TypeError.

**Lesson:** [Engineering Decimal Precision and Rounding Contracts](../../../standard-library/08-decimal/README.md)

## `os-getcwd-process-state`

os.getcwd() reports the current working directory of the process.

**Answer:** true

**Why:** The working directory is process state and provides the usual context for relative filesystem paths.

**Lesson:** [Engineering OS and Filesystem Operations with os and shutil](../../../standard-library/09-os-shutil/README.md)
