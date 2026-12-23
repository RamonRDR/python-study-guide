# Technical Interview Preparation: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `instance-initialization-role`

\_\_init\_\_ initializes an already created instance.

**Answer:** true

**Why:** \_\_init\_\_ initializes instance state; \_\_new\_\_ is the creation hook.

**Lesson:** [Classes and Objects](../../../technical-interview-preparation/05-classes-and-objects/README.md)

## `classmethod-subclass-factory`

An inherited classmethod should create an instance of the calling subclass. What should it call?

- Base(label)
- self(label)
- cls(label)

**Answer:** cls(label)

**Why:** cls is the class bound to the method call; cls(label) respects the calling subclass if its constructor is compatible.

**Lesson:** [Attributes, Methods and Object Behavior](../../../technical-interview-preparation/06-attributes-methods-and-object-behavior/README.md)

## `composition-replaceable-collaborator`

A notifier must use different channels, including a fake in tests, all honoring the same send contract. Which design directly supports replacement?

- Inherit separately from every concrete channel.
- Receive a compatible channel object and delegate.
- Hardcode one channel inside every method.

**Answer:** Receive a compatible channel object and delegate.

**Why:** Composition receives a compatible collaborator and delegates send to it; a shared base class is not required by duck typing.

**Lesson:** [Inheritance, Polymorphism and Composition](../../../technical-interview-preparation/07-inheritance-polymorphism-and-composition/README.md)

## `deepcopy-preserves-internal-alias`

Two dictionary keys refer to the same ordinary list. After deepcopy of the dictionary, what is true of the copied lists?

- Each copied key gets a different list.
- Both keys still reference the original list.
- Both keys share one copied list, not the original.

**Answer:** Both keys share one copied list, not the original.

**Why:** The deep-copy memo preserves the internal alias: both copied keys refer to one new list, separate from the original.

**Lesson:** [Object Identity, References and Copying](../../../technical-interview-preparation/09-object-identity-references-and-copying/README.md)

## `reachable-cache-retention`

A reachable global cache keeps growing; gc.collect() does not reduce its retained entries. What is the best first correction?

- Force collection after every access.
- Disable all cyclic collection.
- Bound retention and measure allocation growth.
- Assume stable RSS proves no retention.

**Answer:** Bound retention and measure allocation growth.

**Why:** Reachable objects are not garbage. Define an eviction/resource budget, remove unnecessary references and measure allocations; collection does not guarantee lower RSS.

**Lesson:** [Python Memory Management](../../../technical-interview-preparation/10-python-memory-management/README.md)

## `exhausted-generator-next`

Which exception is raised by the final next() call?

```python
stream = (x for x in [7])
next(stream)
next(stream)
```

- IndexError
- StopIteration
- ValueError
- TypeError

**Answer:** StopIteration

**Why:** The generator is exhausted after the first value; next() signals exhaustion with StopIteration.

**Lesson:** [Iterators, Generators and Comprehensions](../../../technical-interview-preparation/11-iterators-generators-and-comprehensions/README.md)

## `closure-late-binding-snapshot`

Complete the lambda parameter list so every function captures its own immutable integer at creation time. Enter only the missing text, using no spaces.

```python
functions = []
for i in range(3):
    functions.append(lambda ____: i)
assert [f() for f in functions] == [0, 1, 2]
```

**Answer:** `i=i`

**Why:** A default argument i=i evaluates the current integer when the lambda is created, rather than looking up the final binding later.

**Lesson:** [Closures and Decorators](../../../technical-interview-preparation/12-closures-and-decorators/README.md)

## `context-exit-false-propagation`

After successful entry, returning False from \_\_exit\_\_ automatically suppresses an exception raised by the with body.

**Answer:** false

**Why:** False or None allows the body exception to propagate, provided exit itself does not raise.

**Lesson:** [Context Managers](../../../technical-interview-preparation/13-context-managers/README.md)

## `gil-compound-invariant`

In conventional CPython 3.13, several threads update a shared read-modify-write counter. Which approach preserves the chosen invariant?

- Rely only on the GIL.
- Lock only the read.
- Hold a shared lock across the complete update.

**Answer:** Hold a shared lock across the complete update.

**Why:** All cooperating updates must hold the same lock across the compound operation. The GIL is not an application-level atomicity guarantee.

**Lesson:** [Concurrency, Parallelism and the GIL](../../../technical-interview-preparation/14-concurrency-parallelism-and-the-gil/README.md)

## `http-get-retrieval`

Which HTTP method expresses retrieving a resource representation without requesting a state change?

- POST
- PUT
- DELETE
- GET

**Answer:** GET

**Why:** GET is intended for retrieval and is safe and idempotent.

**Lesson:** [HTTP, REST and Backend Fundamentals](../../../technical-interview-preparation/16-http-rest-and-backend-fundamentals/README.md)

## `authentication-not-object-authorization`

A verified login alone authorizes reading every other user's protected note.

**Answer:** false

**Why:** Authentication establishes identity; object-level authorization must also check access to that specific note.

**Lesson:** [API Contracts, Authentication and Authorization](../../../technical-interview-preparation/17-api-contracts-authentication-and-authorization/README.md)

## `sql-check-null-constraint`

A required SQL column minutes must have a positive value and may not be NULL. Which constraints express both rules?

- CHECK (minutes > 0)
- NOT NULL
- NOT NULL CHECK (minutes > 0)
- UNIQUE

**Answer:** NOT NULL CHECK (minutes > 0)

**Why:** CHECK(minutes > 0) checks the positive predicate but does not itself exclude NULL; add NOT NULL.

**Lesson:** [Relational Databases and SQL](../../../technical-interview-preparation/18-relational-databases-and-sql/README.md)

## `left-join-zero-child-count`

Count completed tasks per group, including groups with zero completed tasks. Which query design preserves those groups?

- LEFT JOIN, filter in WHERE, COUNT(tasks.id).
- LEFT JOIN, filter in ON, COUNT(\*).
- INNER JOIN, filter in ON, COUNT(tasks.id).
- LEFT JOIN, filter in ON, COUNT(tasks.id).

**Answer:** LEFT JOIN, filter in ON, COUNT(tasks.id).

**Why:** LEFT JOIN with tasks.done = 1 in ON preserves unmatched groups; COUNT(tasks.id) ignores null-extended rows and GROUP BY group identity separates names.

**Lesson:** [Joins, Aggregations and Data Relationships](../../../technical-interview-preparation/19-joins-aggregations-and-data-relationships/README.md)

## `transaction-failed-credit-rollback`

In the teaching transfer, the conditional debit succeeded but the target account does not exist. With the documented dedicated transaction, what must happen?

- Commit the debit alone.
- Roll back the debit and report failure.
- Ignore the missing account and report success.

**Answer:** Roll back the debit and report failure.

**Why:** Raise a failure and roll back the uncommitted debit; the transfer is atomic under its transaction contract.

**Lesson:** [Transactions, Indexes and SQL Safety](../../../technical-interview-preparation/20-transactions-indexes-and-sql-safety/README.md)
