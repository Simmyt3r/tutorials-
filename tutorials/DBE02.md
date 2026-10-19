# DBE02: SQL Create, Read, Update, Delete and Joins on Invented Practice Data

**Module ID:** DBE02  
**Field / stage:** DBE · Database Administration and Data Engineering  
**Prerequisites:** [DBE01](DBE01.md) and [DAN05](DAN05.md)  
**Outcome:** Create a small local practice schema, insert invented records, query/join them, and perform safe update/delete operations inside a sandbox transaction or disposable database.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** SQLite/PostgreSQL/MySQL local sandbox or browser playground; disposable invented data.  
**Safety/ethics:** Never practise destructive SQL on production data. Back up or use disposable databases; write WHERE clauses and previews before UPDATE/DELETE.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> DELETE without WHERE is a wonderfully concise way to discover whether your backup process was merely aspirational.

## 1. Why this matters

Database engineers need more than SELECT. Safe data modification requires constraints, transactions, previews and clear understanding of which rows a command will affect.

## 2. Learning objectives

1. Create tables with basic constraints.
2. Insert valid practice records.
3. Read/filter/join data.
4. Update records safely.
5. Delete records safely.
6. Use transaction/preview habits for destructive changes.

## 3. Core model

~~~mermaid
flowchart LR
    Q[Question or requirement] --> E[Evidence and assumptions]
    E --> M[Method]
    M --> O[Output]
    O --> V[Verify]
    V --> C[Communicate result and limits]
~~~

**Text alternative:** Start with a clear question or requirement, identify evidence and assumptions, choose a method, produce an output, verify it, then communicate the result and its limitations.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| CREATE TABLE | Defines a table/schema. |
| INSERT | Adds rows. |
| UPDATE | Changes existing rows. |
| DELETE | Removes rows. |
| Constraint | Rule enforced by the database such as NOT NULL, UNIQUE or foreign key. |
| Transaction | Group of operations committed or rolled back together. |

## 5. Core ideas

### 1. Constraints

Put important integrity rules in the database, not only in application forms.

### 2. CRUD

Create/read/update/delete are basic state operations, but production changes require authorization and review.

### 3. Preview first

Run the equivalent SELECT with the intended WHERE before UPDATE/DELETE.

### 4. Transactions

Use BEGIN/ROLLBACK/COMMIT where supported to make practice changes recoverable.

### 5. Joins

Join using declared keys and inspect cardinality.

### 6. Affected rows

Confirm expected row count after a change; unexpected counts should stop the workflow.

## 6. Guided activity: build and modify a disposable order database

1. Create Customers and Orders with primary/foreign keys.
2. Insert three customers and five synthetic orders.
3. Query completed orders.
4. Join orders to customer names.
5. Preview one UPDATE using SELECT with its WHERE.
6. Run the UPDATE inside a transaction and inspect affected rows.
7. Roll it back, verify restoration, then repeat and commit if correct.
8. Preview/delete one cancelled synthetic order in the same safe pattern.

### Expected evidence

The learner can modify data deliberately and demonstrates preview/transaction/affected-row checks.

## 7. Repeat with different data or assumptions

Add a Product and OrderItem table, then perform one constrained insert/update.

## 8. Independent task: sandbox CRUD lab

Create a disposable three-table database with at least 15 rows and demonstrate safe CRUD plus two joins.

### Deliverables
- Schema SQL.
- Seed data.
- Read queries.
- Two joins.
- Safe UPDATE evidence.
- Safe DELETE evidence.
- Constraint failures.
- Transaction/rollback note.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Inspect result] --> Good{Evidence supports it?}
    Good -->|Yes| Limits[Check scope assumptions and limits]
    Good -->|No| Diagnose[Find data method logic or query problem]
    Diagnose --> Fix[Correct one justified issue]
    Fix --> Retry[Re-run and re-check]
    Retry --> Good
    Limits --> Record[Record result and next action]
~~~

**Text alternative:** Inspect the result. If evidence does not support it, locate the data, method, logic or query problem, correct one justified issue and rerun. If it is supported, still check assumptions and limits before recording the result.

## 10. Model answer / checking guidance

A strong lab intentionally triggers at least one constraint failure and shows that the database rejects invalid state.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| UPDATE without WHERE | Preview target rows. |
| DELETE tested on important data | Use disposable DB. |
| No constraints | Encode integrity. |
| Affected rows ignored | Check count. |
| Foreign key disabled/ignored unknowingly | Verify behavior. |

## 12. Accessibility and low-resource alternatives

Provide SQL scripts and text outputs. A paper transaction trace is acceptable where database software is unavailable.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Schema/constraints | 5 |
| Inserts/reads | 5 |
| Joins | 5 |
| Safe updates | 5 |
| Safe deletes | 5 |
| Transactions/verification | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if destructive queries are run against non-disposable/production data or the learner cannot explain how to restrict affected rows.

## 14. Quick review
1. What does INSERT do?
2. Why preview UPDATE/DELETE?
3. What is a constraint?
4. What is a transaction?
5. What does rollback do?
6. Why check affected-row count?

## 15. Next step

**Previous / related:** [DBE01: Entities, Tables, Keys, Relationships and Normalization](DBE01.md)  
**Next:** [DBE03: Import, Clean, Transform and Validate Datasets](DBE03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.