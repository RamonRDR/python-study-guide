# Program Flow: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `boolean-precedence`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print(not False and False or True)
```

**Answer, the exact output:**

```text
True
```

**Why:** not False is True, then True and False is False; the final or True makes the result True.

**Lesson:** [Conditions, Comparisons, and Boolean Logic](../../../program-flow/01-conditions-comparisons-and-boolean-logic/README.md)

## `chained-comparison-boundary`

The expression 2 \<= 2 \< 5 is True.

**Answer:** true

**Why:** The first comparison includes equality; the second is strict. Both hold.

**Lesson:** [Conditions, Comparisons, and Boolean Logic](../../../program-flow/01-conditions-comparisons-and-boolean-logic/README.md)

## `short-circuit-operand-result`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
print(0 and 9 / 0)
print("" or "ready")
```

**Answer, the exact output:**

```text
0
ready
```

**Why:** 0 is falsy, so and returns 0 without dividing. The empty string is falsy, so or returns the fallback string.

**Lesson:** [Conditions, Comparisons, and Boolean Logic](../../../program-flow/01-conditions-comparisons-and-boolean-logic/README.md)

## `conditional-chain-one-branch`

In one if/elif chain, every truthy condition executes its branch.

**Answer:** false

**Why:** The first truthy branch is selected and the rest of that chain is skipped.

**Lesson:** [if, elif, and else](../../../program-flow/02-if-elif-and-else/README.md)

## `overlapping-threshold-order`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
points = 25
if points >= 10:
    print("basic")
elif points >= 20:
    print("advanced")
```

**Answer, the exact output:**

```text
basic
```

**Why:** The broader threshold >= 10 matches first, so the later >= 20 branch is never reached.

**Lesson:** [if, elif, and else](../../../program-flow/02-if-elif-and-else/README.md)

## `match-guard-fallthrough`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
event = ("size", 3)
match event:
    case ("size", amount) if amount >= 5:
        print("large", amount)
    case ("size", amount):
        print("small", amount)
    case _:
        print("unknown")
```

**Answer, the exact output:**

```text
small 3
```

**Why:** The tuple matches the first pattern but 3 fails the guard >= 5. The second tuple pattern succeeds, producing small 3.

**Lesson:** [match and case: Structural Pattern Matching](../../../program-flow/03-match-and-case/README.md)

## `match-or-alternatives`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
match "retry":
    case "repeat" | "retry":
        print("again")
    case _:
        print("other")
```

**Answer, the exact output:**

```text
again
```

**Why:** The OR pattern matches either literal. retry matches the second alternative.

**Lesson:** [match and case: Structural Pattern Matching](../../../program-flow/03-match-and-case/README.md)

## `match-wildcard`

Replace \_\_\_\_ with the wildcard pattern that matches any remaining subject without binding a name. Enter only the symbol.

```python
match "pause":
    case "start":
        result = "go"
    case ____:
        result = "other"
```

**Answer:** `_`

**Why:** The underscore \_ is the wildcard pattern; it does not capture a name.

**Lesson:** [match and case: Structural Pattern Matching](../../../program-flow/03-match-and-case/README.md)

## `for-accumulator-initial-value`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
total = 10
for value in [2, 3, 4]:
    total += value
print(total)
```

**Answer, the exact output:**

```text
19
```

**Why:** The accumulator begins at 10, then adds 2, 3 and 4, reaching 19.

**Lesson:** [for Loops and Iteration](../../../program-flow/04-for-loops-and-iteration/README.md)

## `for-item-driven`

A Python for loop can process each item of a list directly, without a manually maintained numeric index.

**Answer:** true

**Why:** for gets the next item from the iterable and binds it to the target.

**Lesson:** [for Loops and Iteration](../../../program-flow/04-for-loops-and-iteration/README.md)

## `enumerate-default-start`

enumerate(items) starts its count at 1 when no start is supplied.

**Answer:** false

**Why:** The default start is 0; start=1 is an explicit alternative.

**Lesson:** [range(), enumerate(), and zip()](../../../program-flow/05-range-enumerate-and-zip/README.md)

## `range-stop`

Predict the exact standard output. Put each printed number on its own line, including the final newline. Line endings are normalized to LF.

```python
for number in range(2, 6, 2):
    print(number)
```

**Answer, the exact output:**

```text
2
4
```

**Why:** The progression starts at 2 and advances by 2. It prints 2 and 4. The stop boundary 6 is excluded even though it is a multiple of the step.

**Lesson:** [range(), enumerate(), and zip()](../../../program-flow/05-range-enumerate-and-zip/README.md)

## `while-initial-false`

If a while condition is initially false, its body still executes once.

**Answer:** false

**Why:** while tests before each execution, including the first; an initially false condition means zero body executions.

**Lesson:** [while Loops and State-Driven Repetition](../../../program-flow/06-while-loops-and-state-driven-repetition/README.md)

## `while-state-overshoot`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
value = 1
while value < 8:
    value += 3
print(value)
```

**Answer, the exact output:**

```text
10
```

**Why:** The condition is true at 1, 4 and 7. The next value is 10, which fails the condition; the final printed value is 10.

**Lesson:** [while Loops and State-Driven Repetition](../../../program-flow/06-while-loops-and-state-driven-repetition/README.md)

## `loop-else-break-versus-continue`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
for n in [1, 2, 3]:
    if n == 2:
        continue
    print(n)
else:
    print("done")
for n in [1, 2, 3]:
    if n == 2:
        break
    print(n)
else:
    print("done")
```

**Answer, the exact output:**

```text
1
3
done
1
```

**Why:** The first loop skips 2 and exhausts normally, so prints done. The second stops at 2 with break, skipping its else.

**Lesson:** [break, continue, and Loop else](../../../program-flow/07-break-continue-and-loop-else/README.md)

## `combined-classification-loop`

Predict the exact standard output, including the final newline. Line endings are normalized to LF.

```python
for value in [-2, 0, 5]:
    if value < 0:
        print("low")
    elif value == 0:
        print("zero")
    else:
        print("high")
```

**Answer, the exact output:**

```text
low
zero
high
```

**Why:** Each item gets one label: -2 is low, 0 is zero, and 5 is high. The loop processes all items in order.

**Lesson:** [Choosing and Combining Program Flow](../../../program-flow/08-choosing-and-combining-program-flow/README.md)
