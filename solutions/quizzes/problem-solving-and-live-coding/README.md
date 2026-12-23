# Problem Solving & Live Coding: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `qualifying-minute-sum`

For study times \[19, 20, 21, 2\], sum the minutes of days reaching the 20-minute goal.

- 2
- 41
- 62
- 20

**Answer:** 41

**Why:** 20 and 21 qualify; their sum is 41.

**Lesson:** [Problem-Solving Fundamentals](../../../problem-solving-and-live-coding/01-problem-solving-fundamentals/README.md)

## `capacity-inclusive-boundary`

With valid integers, a group exactly equal to capacity must be rejected.

**Answer:** false

**Why:** Capacity is inclusive; an exactly full group is accepted.

**Lesson:** [Constraints and Edge Cases](../../../problem-solving-and-live-coding/02-constraints-and-edge-cases/README.md)

## `big-o-not-seconds`

An O(n) bound specifies the exact number of seconds for each input length.

**Answer:** false

**Why:** Big O describes asymptotic growth, not elapsed seconds.

**Lesson:** [Algorithmic Complexity](../../../problem-solving-and-live-coding/03-algorithmic-complexity/README.md)

## `repeated-lookup-tradeoff`

Many membership queries reuse a collection of n distinct bounded-size hashable items. Which trade-off is appropriate?

- A set requires no extra storage.
- A set guarantees worst-case constant lookup.
- Trade storage and setup work for expected faster lookup.

**Answer:** Trade storage and setup work for expected faster lookup.

**Why:** A hash set uses O(n) auxiliary storage and expected O(1) lookup under ordinary hashing assumptions; building it takes work.

**Lesson:** [Algorithmic Complexity](../../../problem-solving-and-live-coding/03-algorithmic-complexity/README.md)

## `recursive-sum-trace`

Predict the exact printed output, including the final newline.

```python
def total(n):
    if n == 0:
        return 0
    return n + total(n - 1)

print(total(4))
```

**Answer, the exact output:**

```text
10
```

**Why:** The base case returns zero; unwinding adds 1, 2, 3 and 4, giving 10.

**Lesson:** [Recursion](../../../problem-solving-and-live-coding/04-recursion/README.md)

## `binary-first-match-boundary`

In a half-open binary search for the first index with value at least target, values\[mid\] == target. How should the interval change?

- left = mid + 1
- right = mid
- return mid

**Answer:** right = mid

**Why:** Set right = mid; an earlier equal value may exist, so preserve the lower-bound invariant.

**Lesson:** [Searching Algorithms](../../../problem-solving-and-live-coding/05-searching-algorithms/README.md)

## `insertion-stable-shift`

To keep insertion sort stable for records with equal keys, which earlier records should be shifted?

- >=
- \<
- >
- ==

**Answer:** >

**Why:** Shift strictly greater keys, not equal keys, so original relative order is preserved.

**Lesson:** [Sorting Algorithms](../../../problem-solving-and-live-coding/06-sorting-algorithms/README.md)

## `rolling-window-update`

A fixed window moves one position to the right. Which update avoids summing the whole window again?

- total + outgoing + incoming
- total - outgoing - incoming
- total - outgoing + incoming

**Answer:** total - outgoing + incoming

**Why:** Subtract the outgoing value and add the incoming value; the window retains its size.

**Lesson:** [Problem-Solving Patterns](../../../problem-solving-and-live-coding/07-problem-solving-patterns/README.md)

## `distinct-window-monotonic`

In Longest Distinct Substring, left is 2 and the current character last appeared at index 0. Which new left boundary maintains the invariant?

- 1
- 0
- 2
- 3

**Answer:** 2

**Why:** Use max(left, previous + 1), yielding 2. An occurrence outside the window must not move left backwards.

**Lesson:** [Strings and Numbers Challenges](../../../problem-solving-and-live-coding/08-strings-and-numbers/README.md)

## `flatten-shared-accumulator`

For Flatten Nested Lists, which recursive design avoids repeated copying while preserving duplicates and depth-first order?

- Collect leaves in a set.
- Pass one output list through recursive calls.
- Sort all leaves after traversal.

**Answer:** Pass one output list through recursive calls.

**Why:** Use one new result list; visit nested lists immediately and append each leaf once.

**Lesson:** [Functions and Recursion Challenges](../../../problem-solving-and-live-coding/10-functions-and-recursion/README.md)

## `binary-target-exclusive-end`

In Binary Target Range, the first value >= target is at index 2 and equals target. The first value > target is at index 6. What inclusive pair is returned?

- \[2, 6\]
- \[2, 5\]
- \[-1, -1\]
- \[3, 5\]

**Answer:** \[2, 5\]

**Why:** The upper boundary is exclusive; subtract one, giving \[2, 5\].

**Lesson:** [Searching and Sorting Challenges](../../../problem-solving-and-live-coding/11-searching-and-sorting/README.md)

## `pair-duplicate-multiplicity`

In Sorted Pair Multiplicity, how many index pairs i \< j in \[1, 1, 1, 4, 4\] sum to 5?

- 1
- 2
- 5
- 6

**Answer:** 6

**Why:** There are three positions containing 1 and two containing 4; 3 \* 2 = 6 distinct index pairs.

**Lesson:** [Algorithms and Complexity Challenges](../../../problem-solving-and-live-coding/12-algorithms-and-complexity/README.md)

## `negative-window-initialization`

In Debug Negative Window, best starts at max(0, total). Which change fixes all-negative windows without changing the rolling update?

- best = 0
- best = total
- best = abs(total)

**Answer:** best = total

**Why:** Initialize best = total after computing the first actual window, since zero may not be a valid sum.

**Lesson:** [Debugging Challenges](../../../problem-solving-and-live-coding/13-debugging-challenges/README.md)

## `inventory-order-and-delta`

Inventory Reconciliation receives expected \[\["b",2\],\["a",1\],\["b",3\]\] and actual \[\["a",1\],\["c",2\],\["b",4\]\]. Which output follows the contract?

- \[\["b",5,4,1\],\["c",0,2,-2\]\]
- \[\["c",0,2,2\],\["b",5,4,-1\]\]
- \[\["b",5,4,-1\],\["c",0,2,2\]\]

**Answer:** \[\["b",5,4,-1\],\["c",0,2,2\]\]

**Why:** Aggregate b to expected 5 and actual 4, so delta -1; a is equal and omitted; c is actual-only with delta 2. Preserve expected-first order.

**Lesson:** [Mixed Challenges](../../../problem-solving-and-live-coding/15-mixed-challenges/README.md)
