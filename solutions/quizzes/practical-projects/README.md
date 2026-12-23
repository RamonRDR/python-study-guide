# Practical Projects: quiz answers

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Answer each question before you read the line of the answer. The questions come from the [quiz bank](../../../quizzes/README.md).

## `expense-reject-zero`

Under the expense tracker's contract, an amount of zero is valid.

**Answer:** false

**Why:** Amounts must be positive; zero is rejected without appending a partial record.

**Lesson:** [Expense Tracker](../../../practical-projects/01-expense-tracker/README.md)

## `grade-weight-atomic-rejection`

Assessments already total 80% weight. A valid individual assessment with 30% weight is submitted. What should happen?

- Append and report 110%.
- Silently reduce the new weight to 20%.
- Reject and keep the collection unchanged.
- Clear all previous assessments.

**Answer:** Reject and keep the collection unchanged.

**Why:** The future sum exceeds 100%; reject before appending, leaving the previous collection intact.

**Lesson:** [Grade Calculator](../../../practical-projects/02-grade-calculator/README.md)

## `registration-canonical-uniqueness`

A normalized username is structurally valid but already owned by another registered user. What should the registry do?

- Reject the duplicate.
- Accept because syntax is valid.
- Replace the original account.
- Append a random suffix without asking.

**Answer:** Reject the duplicate.

**Why:** Structural validity is distinct from availability. Reject the duplicate canonical username.

**Lesson:** [User Registration](../../../practical-projects/03-user-registration/README.md)

## `csv-row-rejection-isolated`

A CSV document has the correct header and valid quoting, but one data row has negative duration. How does this analyzer handle it?

- Reject the entire document as a schema error.
- Silently set duration to zero.
- Accept the negative duration.
- Reject that row and keep valid rows.

**Answer:** Reject that row and keep valid rows.

**Why:** A negative duration is a row-level violation: record RejectedRow and retain the other valid rows.

**Lesson:** [CSV Analyzer](../../../practical-projects/04-csv-analyzer/README.md)

## `report-inclusive-boundaries`

Records on both the start date and end date are included in this project's reporting window.

**Answer:** true

**Why:** The reporting window includes both boundaries; equal dates are a valid one-day window.

**Lesson:** [Report Generator](../../../practical-projects/05-report-generator/README.md)

## `organizer-exact-name-atomic-boundary`

On a case-sensitive Linux filesystem, the organizer performs its final casefold collision scan. A non-cooperating process creates a differently cased equivalent name just before the atomic commit. Which guarantee is documented?

- Atomic case-insensitive uniqueness is guaranteed.
- Only exact-name no-replace is atomic; logical casefold uniqueness is not guaranteed against that race.
- The atomic operation always overwrites the existing exact name.
- Windows and Linux provide identical descriptor-pinned guarantees.

**Answer:** Only exact-name no-replace is atomic; logical casefold uniqueness is not guaranteed against that race.

**Why:** RENAME\_NOREPLACE protects the exact destination name atomically, not all casefold-equivalent names on a case-sensitive filesystem.

**Lesson:** [File Organizer](../../../practical-projects/06-file-organizer/README.md)

## `reconciliation-duplicate-source`

Two records in the same source have the same normalized reference. Which behavior does the reconciliation contract require?

- Keep the first.
- Keep the last.
- Sum both amounts.
- Raise ValueError.

**Answer:** Raise ValueError.

**Why:** Duplicate references make the input ambiguous; reject with ValueError instead of silently choosing a record.

**Lesson:** [Fictional Reconciliation Workflow](../../../practical-projects/07-fictional-reconciliation-workflow/README.md)

## `automation-failure-publication`

A valid automation request succeeds at prepare and process, then fails at verify. What must its result retain and publish?

- Publish the partial output and mark success.
- Discard all previous evidence.
- Preserve earlier evidence, skip finalize, mark failed, publish no output.
- Execute finalize as if verification succeeded.

**Answer:** Preserve earlier evidence, skip finalize, mark failed, publish no output.

**Why:** The run fails; finalize is skipped, prior successful evidence is preserved, and output is not published because full success is required.

**Lesson:** [Simulated Automation Flow](../../../practical-projects/08-simulated-automation-flow/README.md)
