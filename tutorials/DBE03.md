# DBE03: Import, Clean, Transform and Validate Datasets

**Module ID:** DBE03  
**Field / stage:** DBE · Database Administration and Data Engineering  
**Prerequisites:** [DBE02](DBE02.md) and [DAN02](DAN02.md)  
**Outcome:** Import a small synthetic dataset into a staging area, clean and transform it reproducibly, then validate row counts, keys and totals before loading final tables.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Spreadsheet + SQL or Python optional; local disposable database.  
**Safety/ethics:** Use synthetic/public-safe data. Never overwrite the only copy of a source file.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> A successful import that quietly changes 2,000 dates into nulls is still technically successful in the way a sinking boat is technically floating until it is not.

## 1. Why this matters

Data engineering depends on controlled movement from source to trustworthy destination. Staging, validation and explicit transformations reduce silent corruption.

## 2. Learning objectives

1. Preserve source data.
2. Use a staging layer.
3. Profile types/duplicates/missing values.
4. Transform fields reproducibly.
5. Validate keys/counts/totals.
6. Reject or quarantine bad rows instead of inventing fixes.

## 3. Core model

~~~mermaid
flowchart LR
    Source[Source or requirement] --> Validate[Validate inputs]
    Validate --> Transform[Transform safely]
    Transform --> Load[Load or apply]
    Load --> Observe[Observe and verify]
    Observe --> Recover[Recover, retry or improve]
~~~

**Text alternative:** Start from a source or requirement, validate inputs, transform them safely, load or apply the result, observe and verify behavior, then recover, retry or improve when needed.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Staging table | Temporary area for raw imported data before final transformation. |
| Schema mapping | Rule mapping source fields/types to destination fields. |
| Transformation | Intentional conversion/derivation of data. |
| Validation | Check that output meets expected rules. |
| Quarantine | Separate location for invalid/problem rows. |
| Idempotent | Safe to rerun without creating unintended duplicate effects. |

## 5. Core ideas

### 1. Preserve source

Keep immutable source files/checksums or versioned copies.

### 2. Stage first

Import permissively enough to inspect source problems before enforcing final schema.

### 3. Profile

Count rows, nulls, distinct keys, type failures and ranges before transformation.

### 4. Transform explicitly

Normalize dates, categories and numeric units with documented rules.

### 5. Reject versus invent

Invalid records can be quarantined for review; do not fabricate missing values to satisfy constraints.

### 6. Validate end-to-end

Compare source/stage/final counts, rejected counts, key uniqueness and selected control totals.

## 6. Guided activity: load a messy synthetic sales CSV

1. Preserve the raw CSV.
2. Import into a staging table with source_row_id.
3. Count source and staging rows.
4. Profile blank order IDs, duplicate IDs, date formats and amount types.
5. Write transformations for whitespace, dates and standardized status values.
6. Quarantine rows with missing required order ID rather than inventing one.
7. Load valid rows to final tables.
8. Verify source = loaded + quarantined, unique key count and one amount total.
9. Document all rules.

### Expected evidence

Every source row is accounted for and the final dataset passes declared key/type/total checks.

## 7. Repeat with a different scenario

Use a student-attendance or farm-visit CSV with different validation rules.

## 8. Independent task: validated import package

Import and transform a 30–50-row synthetic dataset into a local relational schema with staging, quarantine and validation evidence.

### Deliverables
- Raw/source record.
- Staging schema.
- Profile report.
- Transformation rules.
- Quarantine report.
- Final load.
- Count/key/total checks.
- Rerun/idempotency note.

## 9. Failure and recovery flow

~~~mermaid
flowchart TD
    Run[Run step] --> Expected{Expected result?}
    Expected -->|Yes| Record[Record state and evidence]
    Expected -->|No| Stop[Stop downstream change]
    Stop --> Diagnose[Inspect source logs counts and checks]
    Diagnose --> Fix[Correct one cause or restore checkpoint]
    Fix --> Retry[Retry safely]
    Retry --> Expected
~~~

**Text alternative:** Run a step and verify it. If it differs from expectations, stop downstream change, inspect sources/logs/counts, correct one cause or restore a checkpoint, and retry safely.

## 10. Model answer / checking guidance

A strong pipeline accounts for invalid rows explicitly rather than deleting them silently.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Import directly into production table | Stage first. |
| Bad date coerced silently | Quarantine/report. |
| Row count only validation | Also test keys/types/totals. |
| Source overwritten | Preserve raw. |
| Rerun duplicates records | Design idempotency. |

## 12. Accessibility and low-resource alternatives

Use spreadsheets and paper mapping tables if SQL/Python is unavailable; the conceptual staging-validation workflow remains required.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Source/staging | 5 |
| Profiling | 5 |
| Transformations | 5 |
| Quarantine | 5 |
| Validation | 5 |
| Rerun/documentation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if rows disappear without accounting, source data is destroyed, or invalid values are invented to make the load pass.

## 14. Quick review
1. What is staging?
2. What is quarantine?
3. Why preserve source data?
4. What is schema mapping?
5. What does idempotent mean?
6. Why verify control totals?

## 15. Next step

**Previous / related:** [DBE02: SQL CRUD and Joins](DBE02.md)  
**Next:** [DBE04: Permissions, Indexes, Backups and Migrations](DBE04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.