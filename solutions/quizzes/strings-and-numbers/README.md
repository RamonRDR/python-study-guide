# Strings and Numbers: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `string-negative-index`

The index -1 of a nonempty string reads its first character.

**Answer:** false

**Why:** Negative indexes count from the end; -1 selects the last character.

**Lesson:** [String creation and indexing](../../../strings-and-numbers/01-string-creation-and-indexing/README.md)

## `string-slice-exclusive-stop`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print("planet"[1:4])
```

**Answer, the exact output:**

```text
lan
```

**Why:** Indexes 1 through 3 are selected; index 4 is excluded.

**Lesson:** [String creation and indexing](../../../strings-and-numbers/01-string-creation-and-indexing/README.md)

## `string-zero-index`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print("orbit"[0])
```

**Answer, the exact output:**

```text
o
```

**Why:** Index 0 reads the first character.

**Lesson:** [String creation and indexing](../../../strings-and-numbers/01-string-creation-and-indexing/README.md)

## `replace-does-not-mutate`

Calling text.replace("a", "b") without assigning its result changes the original string referenced by text.

**Answer:** false

**Why:** replace returns the transformed string; the original string is immutable.

**Lesson:** [Common string methods](../../../strings-and-numbers/02-common-string-methods/README.md)

## `split-preserves-empty-fields`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
parts = "red||blue".split("|")
print("/".join(parts))
```

**Answer, the exact output:**

```text
red//blue
```

**Why:** An explicit separator preserves the empty field between adjacent delimiters; join inserts / between all three fields.

**Lesson:** [Common string methods](../../../strings-and-numbers/02-common-string-methods/README.md)

## `strip-surrounding-whitespace`

Replace \_\_\_\_ with the string method that removes whitespace from both ends by default. Enter only the method name.

```python
clean = "  blue sky  ".____()
```

**Answer:** `strip`

**Why:** strip() removes surrounding whitespace, not the interior space.

**Lesson:** [Common string methods](../../../strings-and-numbers/02-common-string-methods/README.md)

## `division-zero-error`

Which exception does this expression raise?

```python
print(5 / 0)
```

- TypeError
- ZeroDivisionError
- ValueError
- NameError

**Answer:** ZeroDivisionError

**Why:** Division by zero raises ZeroDivisionError.

**Lesson:** [int, float, and bool](../../../strings-and-numbers/03-int-float-and-bool/README.md)

## `negative-floor-remainder`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print(-8 // 3, -8 % 3)
```

**Answer, the exact output:**

```text
-3 1
```

**Why:** Floor division rounds toward negative infinity: -8 // 3 is -3. The corresponding remainder is 1 because -8 = (-3) × 3 + 1.

**Lesson:** [int, float, and bool](../../../strings-and-numbers/03-int-float-and-bool/README.md)

## `positive-remainder`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print(17 % 5)
```

**Answer, the exact output:**

```text
2
```

**Why:** 17 = 5 × 3 + 2; % returns 2.

**Lesson:** [int, float, and bool](../../../strings-and-numbers/03-int-float-and-bool/README.md)

## `true-division-integers`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print(8 / 4)
```

**Answer, the exact output:**

```text
2.0
```

**Why:** True division of 8 by 4 produces the float 2.0, even though the quotient is whole.

**Lesson:** [int, float, and bool](../../../strings-and-numbers/03-int-float-and-bool/README.md)

## `absolute-distance-zero`

Replace \_\_\_\_ with the built-in function that returns the magnitude of this negative integer. Enter only the function name.

```python
magnitude = ____(-11)
```

**Answer:** `abs`

**Why:** abs(-11) returns 11, the distance from zero.

**Lesson:** [Numeric built-ins](../../../strings-and-numbers/04-numeric-builtins/README.md)

## `round-ties-to-even`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print(round(6.5))
print(round(7.5))
```

**Answer, the exact output:**

```text
6
8
```

**Why:** For exact half-way cases, round chooses the nearest even integer: 6 and 8.

**Lesson:** [Numeric built-ins](../../../strings-and-numbers/04-numeric-builtins/README.md)
