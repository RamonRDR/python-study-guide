# Functions: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `definition-body-delayed`

Executing a def statement for an ordinary function with a simple body does not execute that body; a subsequent call can execute it.

**Answer:** true

**Why:** def creates and binds the function; the body runs when it is called.

**Lesson:** [Defining and Calling Functions](../../../functions/01-defining-and-calling-functions/README.md)

## `missing-required-argument`

Which error category occurs when this code reaches show\_city()?

```python
def show_city(city):
    print(city)

show_city()
```

- SyntaxError
- ValueError
- NameError
- TypeError

**Answer:** TypeError

**Why:** TypeError occurs because the required city parameter has no supplied argument. The function body does not run; a call such as show\_city("Lima") supplies the missing argument.

**Lesson:** [Parameters and Arguments](../../../functions/02-parameters-and-arguments/README.md)

## `positional-argument-binding`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
def show_difference(left, right):
    print(left - right)

show_difference(8, 3)
```

**Answer, the exact output:**

```text
5
```

**Why:** The first argument binds to left and the second to right. 8 - 3 is 5.

**Lesson:** [Parameters and Arguments](../../../functions/02-parameters-and-arguments/README.md)

## `implicit-none-return`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
def announce():
    print("ready")

result = announce()
print(result)
```

**Answer, the exact output:**

```text
ready
None
```

**Why:** The function prints ready and reaches its end without a return expression. Its result is None, which the caller then prints.

**Lesson:** [Return Values](../../../functions/03-return-values/README.md)

## `return-keyword`

Replace only \_\_\_\_ with the Python keyword that sends the computed value back to the caller. Enter the keyword alone, with no spaces.

```python
def double(number):
    ____ number * 2
```

**Answer:** `return`

**Why:** return sends the evaluated expression to the caller and ends the current call. print would display a value instead.

**Lesson:** [Return Values](../../../functions/03-return-values/README.md)

## `local-before-assignment`

Which most specific built-in exception is raised when show() is called?

```python
amount = 3
def show():
    print(amount)
    amount = 7

show()
```

- NameError
- TypeError
- UnboundLocalError
- ValueError

**Answer:** UnboundLocalError

**Why:** The assignment makes amount local throughout the function. The earlier read is unbound, so Python raises UnboundLocalError, a subclass of NameError.

**Lesson:** [Scope](../../../functions/04-scope/README.md)

## `local-binding-shadow`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
amount = 3
def show():
    amount = 7
    print(amount)

show()
print(amount)
```

**Answer, the exact output:**

```text
7
3
```

**Why:** The assignment inside show() creates a local binding; the module's value remains 3.

**Lesson:** [Scope](../../../functions/04-scope/README.md)

## `type-hints-runtime`

Python automatically rejects every function call in which an argument does not match its type hint, even without an explicit runtime check.

**Answer:** false

**Why:** False. Type hints describe intended types and can support static checking, but Python does not enforce them by itself. The function body may still raise an exception for another reason.

**Lesson:** [Type Hints](../../../functions/05-type-hints/README.md)

## `default-argument-omission`

Given def power(base, exponent=2): followed by a valid body, power(4) binds exponent to 2 when the second argument is omitted.

**Answer:** true

**Why:** The stored default supplies the missing exponent; an explicit argument could override it.

**Lesson:** [Default Values](../../../functions/06-default-values/README.md)

## `mutable-default-reuse`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
def add(value, values=[]):
    values.append(value)
    return values

print(add(1))
print(add(8, []))
print(add(3))
```

**Answer, the exact output:**

```text
[1]
[8]
[1, 3]
```

**Why:** The omitted argument reuses one default list. The explicit empty list is separate, so its 8 does not affect the default; the final default list is \[1, 3\].

**Lesson:** [Default Values](../../../functions/06-default-values/README.md)

## `variadic-collection-shapes`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
def inspect(first, *extras, **options):
    print(first)
    print(extras)
    print(options["mode"])

inspect(5, 6, 7, mode="fast")
```

**Answer, the exact output:**

```text
5
(6, 7)
fast
```

**Why:** The required first parameter receives 5. The extra positional arguments form the tuple (6, 7); the extra named argument forms a dictionary containing mode.

**Lesson:** [*args and **kwargs](../../../functions/07-args-and-kwargs/README.md)

## `function-result-pipeline`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
def double(value):
    return value * 2

def add_one(value):
    return value + 1

middle = double(3)
final = add_one(middle)
print(middle, final)
```

**Answer, the exact output:**

```text
6 7
```

**Why:** double(3) yields 6; add\_one receives 6 and returns 7. The intermediate value remains 6.

**Lesson:** [Functions Working Together](../../../functions/08-functions-working-together/README.md)

## `discarded-return-does-not-rebind`

If increase(n) only returns n + 1 and does not mutate any state, calling increase(score) without assigning its result changes the caller's integer score.

**Answer:** false

**Why:** The returned integer is discarded; assignment would be needed to rebind the caller's name.

**Lesson:** [Data Flow Between Functions](../../../functions/09-data-flow-between-functions/README.md)

## `parameter-rebind-versus-mutation`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
def change(items):
    items.append(2)
    items = [9]
    return items

original = [1]
result = change(original)
print(original)
print(result)
```

**Answer, the exact output:**

```text
[1, 2]
[9]
```

**Why:** The first call mutates the shared list by appending 2. Rebinding the local parameter to \[9\] does not change the caller's binding. The returned list is separate.

**Lesson:** [Data Flow Between Functions](../../../functions/09-data-flow-between-functions/README.md)
