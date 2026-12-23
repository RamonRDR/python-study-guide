# Fundamentals: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `source-file-extension`

A .py file commonly stores Python source code.

**Answer:** true

**Why:** The extension identifies the usual source-file format; the interpreter executes its contents.

**Lesson:** [How Python runs a program](../../../fundamentals/01-how-python-runs-a-program/README.md)

## `input-digits-text`

When input() reads the characters 42 typed by a user, it returns the string "42" without converting it to an integer.

**Answer:** true

**Why:** input() returns text; numeric conversion requires a separate operation.

**Lesson:** [print() and input()](../../../fundamentals/02-print-and-input/README.md)

## `print-custom-separator`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print("A", "B", sep="/")
```

**Answer, the exact output:**

```text
A/B
```

**Why:** sep inserts / between the two values; the default ending remains a newline.

**Lesson:** [print() and input()](../../../fundamentals/02-print-and-input/README.md)

## `print-literal`

Predict the exact standard output. Enter the text without quotation marks and include the final newline. Line endings are normalized to LF.

```python
print("Ready")
```

**Answer, the exact output:**

```text
Ready
```

**Why:** print() displays the string content, not its source-code quotation marks. By default it appends a newline.

**Lesson:** [print() and input()](../../../fundamentals/02-print-and-input/README.md)

## `assignment-symbol`

Replace only \_\_\_\_ with the assignment operator. Enter only the symbol, without spaces.

```python
score ____ 8
```

**Answer:** `=`

**Why:** = binds the evaluated value on the right to the name on the left.

**Lesson:** [Variables and naming](../../../fundamentals/03-variables-and-naming/README.md)

## `reassignment-order`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
score = 4
score = score + 3
print(score)
```

**Answer, the exact output:**

```text
7
```

**Why:** The right side uses the old score 4; its result 7 is assigned back to score before printing.

**Lesson:** [Variables and naming](../../../fundamentals/03-variables-and-naming/README.md)

## `decimal-literal-type`

The literal 2.5 creates a value of type float.

**Answer:** true

**Why:** A decimal-point numeric literal such as 2.5 is a floating-point value.

**Lesson:** [Built-in data types](../../../fundamentals/04-built-in-data-types/README.md)

## `quoted-digits-type`

What is the built-in type of the literal "12"?

- int
- float
- str
- bool

**Answer:** str

**Why:** Quotation marks create a string even when its characters are digits.

**Lesson:** [Built-in data types](../../../fundamentals/04-built-in-data-types/README.md)

## `bool-int-exact-versus-compatible`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print(isinstance(True, int))
print(type(True) is int)
print(type(True) is bool)
```

**Answer, the exact output:**

```text
True
False
True
```

**Why:** bool is a subclass of int, so isinstance(True, int) succeeds, but type(True) is int is false. The exact type is bool.

**Lesson:** [type() and isinstance()](../../../fundamentals/05-type-and-isinstance/README.md)

## `exact-type-function`

Replace only \_\_\_\_ with the built-in function that reports the exact runtime type of value. Enter its name without parentheses or spaces.

```python
value = 9
kind = ____(value)
```

**Answer:** `type`

**Why:** type(value) returns its exact type object; isinstance() instead tests compatibility with a supplied type.

**Lesson:** [type() and isinstance()](../../../fundamentals/05-type-and-isinstance/README.md)

## `integer-text-conversion`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print(int("14") + 1)
```

**Answer, the exact output:**

```text
15
```

**Why:** int converts the string to the integer 14, so the addition produces 15.

**Lesson:** [Type conversion](../../../fundamentals/06-type-conversion/README.md)

## `nonempty-false-text`

bool("False") returns False because it interprets the English word.

**Answer:** false

**Why:** bool tests truthiness rather than parsing words. A nonempty string is truthy.

**Lesson:** [Type conversion](../../../fundamentals/06-type-conversion/README.md)
