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
flowchart TD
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

### Separate engine capabilities from a role plan

| Intended role | Needed access | SQLite learning route |
| --- | --- | --- |
| Reporter | Read permitted report data | Test a read-only connection; no native per-user GRANT/REVOKE model here |
| App writer | Only required application changes | Application/OS access design; not proved by a label |
| Migration operator | Approved schema changes | Separate controlled operation, not routine app privilege |

PostgreSQL/MySQL roles require engine-specific commands and tests. SQLite file access is not a substitute for implemented multi-user authentication or per-table privileges. Keep unavailable role enforcement marked DESIGN ONLY. Read-only mode can demonstrate write denial for that connection, not a full security boundary against the file owner.

### Runnable backup/restore helpers

Use the DBE02 seed in an otherwise disposable source.db. Save as backup_demo.py:

~~~python
from contextlib import closing
from pathlib import Path
import sqlite3

def snapshot(source, destination):
    source, destination = Path(source).resolve(), Path(destination).resolve()
    if source == destination:
        raise ValueError("source and destination must differ")
    if not source.is_file():
        raise FileNotFoundError("source database not found")
    # Reserve a new disposable output, refusing any existing path.
    with destination.open('xb'):
        pass
    try:
        with closing(sqlite3.connect(source.as_uri() + '?mode=ro', uri=True)) as src:
            with closing(sqlite3.connect(destination)) as dst:
                src.backup(dst)
    except Exception:
        # A failed attempt may leave an incomplete output; never call it verified.
        raise

def verify_orders(path):
    uri = Path(path).resolve().as_uri() + '?mode=ro'
    with closing(sqlite3.connect(uri, uri=True)) as con:
        integrity = con.execute('PRAGMA integrity_check').fetchone()[0]
        rows = con.execute(
            'SELECT order_id, customer_id, status FROM orders ORDER BY order_id').fetchall()
        return integrity, rows
~~~

In an interactive Python session:

~~~python
from backup_demo import snapshot, verify_orders
snapshot('source.db', 'backup.db')
snapshot('backup.db', 'restored.db')
assert verify_orders('source.db') == verify_orders('restored.db')
assert verify_orders('restored.db')[0] == 'ok'
~~~

This checks selected known rows and SQLite structural integrity; also compare required schema, order_items, counts and totals for a complete application restore. A successful snapshot must not be treated as a backup stored independently if it remains on the same device. An incomplete failed destination must be diagnosed; the helper never silently overwrites it on retry. Do not copy a live SQLite database by grabbing only its main file while ignoring journal/WAL state.

### Index and migration lab

~~~sql
EXPLAIN QUERY PLAN SELECT order_id FROM orders WHERE customer_id='C01';
CREATE INDEX idx_orders_customer ON orders(customer_id);
EXPLAIN QUERY PLAN SELECT order_id FROM orders WHERE customer_id='C01';
BEGIN;
ALTER TABLE orders ADD COLUMN note TEXT;
CREATE TABLE schema_migrations (
  version INTEGER PRIMARY KEY, description TEXT NOT NULL
);
INSERT INTO schema_migrations VALUES (1,'Add optional order note');
COMMIT;
~~~

Inspect PRAGMA table_info(orders), the migration record and unchanged order/item totals. A query-plan change can support the index rationale, but a tiny fixture does not prove a meaningful speedup. Do not claim a benchmark without measurement.

**Recovery plan:** Keep the pre-migration snapshot. Restore into a separate path and compare it before deciding on cutover. Restoring an old snapshot can lose later writes, so it is not a universally safe automatic “down” migration. For this disposable exercise, record the schema difference and verified recovery path without replacing the original.

**Sources:** [SQLite foreign keys](https://www.sqlite.org/foreignkeys.html), [SQLite backup API](https://www.sqlite.org/backup.html), [Python sqlite3](https://docs.python.org/3/library/sqlite3.html).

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

### Review answers

1. Give only the permissions needed for the intended task.
2. Indexes require storage and maintenance on writes; benefit depends on workload.
3. After a separate restore is checked against required known data/schema and recovery scope.
4. A versioned schema/data change with validation and recovery plan.
5. Return to a defined prior state; prior writes and migration reversibility must be considered.
6. Existing rows may violate a new constraint; discover and resolve that with evidence first.

### Targeted verification — 28 October 2026

SQLite backup/restore, selected known rows/integrity, customer-index query-plan selection and note-column/migration checks passed locally. No index speedup, PostgreSQL/MySQL roles or off-device disaster-recovery capability is claimed.

## 15. Next step

**Previous / related:** [DBE03: Import, Clean, Transform and Validate Datasets](DBE03.md)  
**Next:** [DBE05: ETL/ELT Pipelines, Scheduling, Observability and Recovery](DBE05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.