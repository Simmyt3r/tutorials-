# DBE04: Database Permissions, Indexes, Backups and Migrations

**Module ID:** DBE04  
**Field / stage:** DBE · Database Administration and Data Engineering  
**Prerequisites:** [DBE03](DBE03.md), [I10](I10.md) and basic SQL  
**Outcome:** Harden a disposable database with least-privilege roles, justify one index, create/verify a backup and apply a reversible schema migration.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Local/disposable PostgreSQL/MySQL/SQLite where features permit, or precise paper simulation.  
**Safety/ethics:** Never practise privilege escalation or destructive migrations on production. Use synthetic data and backups.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> A backup you have never restored is mostly a comforting story about a file.

## 1. Why this matters

Databases must protect who can read/change data, serve common queries efficiently and survive schema changes or failures. Security and recovery are operational features, not post-launch decorations.

## 2. Learning objectives

1. Apply least privilege conceptually/practically.
2. Explain index benefit/cost.
3. Create and verify a backup.
4. Design forward/backward migration.
5. Check schema/data before and after migration.
6. Document rollback/recovery conditions.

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
| Role | Database identity/group with privileges. |
| Privilege | Permission such as SELECT or UPDATE. |
| Index | Additional structure accelerating some queries at storage/write cost. |
| Backup | Restorable copy/snapshot of data/schema. |
| Migration | Versioned schema/data change. |
| Rollback | Return to prior safe state/version. |

## 5. Core ideas

### 1. Least privilege

Application/reporting/migration roles should receive only required permissions.

### 2. Indexes

Indexes help selected lookup/sort/join patterns but add write/storage overhead; do not index every column by reflex.

### 3. Backup

A backup must include enough schema/data and be restorable within the intended recovery goal.

### 4. Restore test

Verify by restoring into a separate disposable environment and checking known rows/counts.

### 5. Migrations

Schema changes should be versioned, reviewed and tested on representative data.

### 6. Rollback/forward fix

Some migrations are easily reversible; others need backups or forward repair. Plan before applying.

## 6. Guided activity: harden and migrate a practice database

1. Create/describe an app role and read-only reporting role.
2. Grant only needed privileges.
3. Choose one frequently filtered foreign-key/date field and justify an index.
4. Record a query plan/timing conceptually before/after if tools permit.
5. Create a backup/export.
6. Restore it into a separate disposable database and verify known counts.
7. Write a migration adding one nullable column or new table.
8. Apply and validate it.
9. Write rollback/down plan or explain why restore/forward fix is safer.

### Expected evidence

The learner demonstrates least privilege and proves the backup can restore known data.

## 7. Repeat with a different scenario

Perform a migration adding a uniqueness constraint after checking duplicate data first.

## 8. Independent task: database operations safety pack

Prepare a disposable database with role/privilege design, one justified index, tested backup and reversible migration.

### Deliverables
- Role/privilege matrix.
- Index rationale.
- Backup command/process.
- Restore evidence.
- Migration.
- Validation checks.
- Rollback/forward-fix plan.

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

A strong operations plan treats restore evidence as more important than the mere existence of a backup file.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| App uses admin/root role | Restrict privileges. |
| Index every field | Match query workload. |
| Backup never restored | Test restore. |
| Migration applied before checking existing data | Preflight. |
| Rollback assumed trivial | Plan explicitly. |

## 12. Accessibility and low-resource alternatives

Exact commands may be supplied; learners can explain privilege/index/migration choices in accessible text. No production infrastructure is required.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Permissions | 5 |
| Index reasoning | 5 |
| Backup | 5 |
| Restore test | 5 |
| Migration | 5 |
| Rollback/validation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner uses unrestricted admin credentials for routine app access, claims an untested backup is verified, or applies destructive migration to valuable data.

## 14. Quick review
1. What is least privilege?
2. Why can indexes cost something?
3. When is a backup verified?
4. What is a migration?
5. What is rollback?
6. Why preflight data before new constraints?

## 15. Next step

**Previous / related:** [DBE03: Import, Clean, Transform and Validate Datasets](DBE03.md)  
**Next:** [DBE05: ETL/ELT Pipelines, Scheduling, Observability and Recovery](DBE05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.