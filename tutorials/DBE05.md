# DBE05: ETL/ELT Pipelines, Scheduling, Observability and Failure Recovery

**Module ID:** DBE05  
**Field / stage:** DBE · Database Administration and Data Engineering  
**Prerequisites:** [DBE04](DBE04.md), [DAN06](DAN06.md) and basic scripting/database concepts  
**Outcome:** Design and run or simulate a small restartable pipeline with checkpoints, validation, logs, safe retries and a clear failure-recovery path.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Local scripts/SQL, cron-like schedule simulation or workflow diagram; no cloud service required.  
**Safety/ethics:** Use disposable/synthetic data. Do not configure unattended jobs with plaintext secrets in repositories.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> A pipeline that succeeds only when watched by its author is more of a ceremony than infrastructure.

## 1. Why this matters

Recurring data work needs scheduling, state tracking, observable progress and restart behavior. Pipelines should fail loudly, preserve evidence and avoid duplicating data when retried.

## 2. Learning objectives

1. Explain ETL versus ELT.
2. Break a pipeline into restartable stages.
3. Design schedule/state/checkpoints.
4. Create logs and validation metrics.
5. Use idempotent retry patterns.
6. Define alert, recovery and reprocessing behavior.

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
| ETL | Extract, transform, then load. |
| ELT | Extract, load, then transform in the target system. |
| Pipeline | Ordered automated/semi-automated data-processing stages. |
| Checkpoint | Recorded successful stage/state for restart. |
| Observability | Logs/metrics/state showing pipeline behavior. |
| Retry | Reattempt after failure under controlled conditions. |

## 5. Core ideas

### 1. ETL versus ELT

Choice depends on source/target capabilities, governance, volume and transformation needs.

### 2. Stages

Separate extract, validate, transform, load and publish so failures can be isolated.

### 3. State/checkpoints

Record what batch/date/file has completed to avoid guessing after interruption.

### 4. Idempotency

Retries should not create duplicate rows or double-apply transformations.

### 5. Observability

Track run ID, timestamps, row counts, rejected rows, duration and failure reason.

### 6. Recovery

Stop downstream publication on failed validation, repair cause, reprocess the affected batch and verify downstream consistency.

## 6. Guided activity: build a daily synthetic sales pipeline

1. Define source file naming/date pattern.
2. Assign a run_id and source checksum.
3. Stage/import the batch.
4. Validate row count, required keys and amounts.
5. Transform standardized fields.
6. Upsert/load using a stable business key or batch key.
7. Record success checkpoint.
8. Simulate failure after transform but before load.
9. Restart from safe state without duplicating prior rows.
10. Write alert/recovery note and final validation.

### Expected evidence

A retry produces the same final logical data as one successful run and logs enough evidence to diagnose failure.

## 7. Repeat with a different scenario

Use weekly attendance or sensor files.

## 8. Independent task: restartable mini-pipeline

Build or fully specify a three-to-five-stage pipeline for a recurring synthetic dataset, including one staged failure and recovery.

### Deliverables
- Pipeline diagram.
- ETL/ELT choice.
- Run/checkpoint schema.
- Validation metrics.
- Logging fields.
- Failure simulation.
- Retry/recovery evidence.
- Publication rule.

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

A strong pipeline refuses to publish downstream results when validation fails and can explain exactly which batch/run was processed.

### Runnable strict-batch reference

Save as pipeline.py. This intentionally small **Python/SQLite** example accepts only the four declared CSV columns. It stages raw row JSON, rejects all members of a duplicate ID group and publishes nothing from a batch with any rejected row. IDs are unique **within a versioned batch snapshot**, not a global business ledger. Downstream reports must select the intended published batch rather than sum multiple versions.

~~~python
from collections import Counter
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
import csv
import hashlib
import io
import json
import sqlite3
import time
import uuid

def initialize(path):
    if Path(path).exists():
        raise FileExistsError("choose a new practice database")
    with closing(sqlite3.connect(path)) as con:
        con.executescript("""
            PRAGMA foreign_keys = ON;
            CREATE TABLE batches (
              batch_id TEXT PRIMARY KEY NOT NULL, checksum TEXT NOT NULL,
              source_name TEXT NOT NULL, status TEXT NOT NULL);
            CREATE TABLE stage (
              batch_id TEXT NOT NULL REFERENCES batches(batch_id),
              row_no INTEGER, raw_json TEXT NOT NULL, reason TEXT NOT NULL,
              PRIMARY KEY(batch_id,row_no));
            CREATE TABLE final (
              batch_id TEXT NOT NULL REFERENCES batches(batch_id),
              order_id TEXT NOT NULL, qty INTEGER NOT NULL CHECK(typeof(qty)='integer' AND qty>0),
              unit_price INTEGER NOT NULL CHECK(typeof(unit_price)='integer' AND unit_price>=0),
              service TEXT NOT NULL, PRIMARY KEY(batch_id,order_id));
            CREATE INDEX idx_final_service ON final(batch_id,service);
            CREATE TABLE runs (
              run_id TEXT PRIMARY KEY NOT NULL, batch_id TEXT NOT NULL REFERENCES batches(batch_id),
              started TEXT, ended TEXT, status TEXT,
              source_count INTEGER, accepted INTEGER, rejected INTEGER,
              loaded_count INTEGER, final_count INTEGER,
              duration_seconds REAL, error TEXT);
            CREATE TABLE schema_migrations (
              version INTEGER PRIMARY KEY, description TEXT NOT NULL);
            INSERT INTO schema_migrations VALUES (1,'Initial practice pipeline');
        """)

def connect_existing(path):
    if not Path(path).is_file():
        raise FileNotFoundError("practice database not found")
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    return con

def read_source(source):
    raw = Path(source).read_bytes()
    if len(raw) > 1000000:
        raise ValueError("practice file exceeds one MB")
    reader = csv.DictReader(io.StringIO(raw.decode('utf-8')), strict=True)
    if reader.fieldnames != ['order_id', 'qty', 'unit_price', 'service']:
        raise ValueError("unexpected CSV header")
    rows = list(reader)
    if not 1 <= len(rows) <= 1000:
        raise ValueError("supply 1-1000 practice rows")
    counts = Counter((r.get('order_id') or '').strip() for r in rows)
    good, staged = [], []
    for number, row in enumerate(rows, 1):
        reason = []
        if None in row or any(value is None for value in row.values()):
            reason.append("field count")
        else:
            oid = row['order_id'].strip()
            if not oid or len(oid) > 40:
                reason.append("invalid ID")
            if counts[oid] > 1:
                reason.append("duplicate ID")
            nums = []
            for name in ['qty', 'unit_price']:
                value = row[name].strip()
                if not value or len(value)>9 or not value.isascii() or not value.isdigit():
                    reason.append("invalid " + name)
                    nums.append(None)
                else:
                    nums.append(int(value))
            if nums[0] == 0:
                reason.append("qty must be positive")
            service = row['service'].strip().title()
            if not service:
                reason.append("missing service")
            if not reason:
                good.append((oid, nums[0], nums[1], service))
        staged.append((number, json.dumps(row, ensure_ascii=False), "; ".join(reason)))
    return hashlib.sha256(raw).hexdigest(), good, staged

def stamp():
    return datetime.now(timezone.utc).isoformat()

def finish(con, run_id, status, loaded, final_count, error, clock):
    con.execute("""UPDATE runs SET ended=?,status=?,loaded_count=?,final_count=?,
                   duration_seconds=?,error=? WHERE run_id=?""",
                (stamp(),status,loaded,final_count,time.perf_counter()-clock,error,run_id))

def load_batch(database, source, batch_id, fail_after=None):
    if type(batch_id) is not str or not batch_id.strip() or len(batch_id)>80:
        raise ValueError("use a nonblank short batch ID")
    checksum, good, staged = read_source(source)
    rejected = len(staged)-len(good)
    expected_total = sum(qty*price for _,qty,price,_ in good)
    clock, run_id = time.perf_counter(), uuid.uuid4().hex
    with closing(connect_existing(database)) as con:
        previous = con.execute("SELECT checksum,status FROM batches WHERE batch_id=?",
                               (batch_id,)).fetchone()
        if previous and previous[0] != checksum:
            raise ValueError("batch ID already identifies different source bytes")
        with con:
            con.execute("INSERT OR IGNORE INTO batches VALUES (?,?,?,?)",
                        (batch_id,checksum,Path(source).name,"STAGED"))
            con.executemany("INSERT OR IGNORE INTO stage VALUES (?,?,?,?)",
                            [(batch_id,*row) for row in staged])
            con.execute("""INSERT INTO runs
                (run_id,batch_id,started,status,source_count,accepted,rejected)
                VALUES (?,?,?,?,?,?,?)""",
                (run_id,batch_id,stamp(),"RUNNING",len(staged),len(good),rejected))
        if rejected:
            with con:
                con.execute("UPDATE batches SET status='VALIDATION_FAILED' WHERE batch_id=?",
                            (batch_id,))
                finish(con,run_id,"VALIDATION_FAILED",0,0,"row validation",clock)
            return "VALIDATION_FAILED", 0
        try:
            with con:
                if previous and previous[1] == "PUBLISHED":
                    actual = con.execute(
                        "SELECT COUNT(*),COALESCE(SUM(qty*unit_price),0) FROM final WHERE batch_id=?",
                        (batch_id,)).fetchone()
                    if actual != (len(good),expected_total):
                        raise RuntimeError("published control totals changed")
                    finish(con,run_id,"REPLAYED",0,actual[0],"",clock)
                    return "REPLAYED", actual[0]
                for number, row in enumerate(good, 1):
                    con.execute("INSERT INTO final VALUES (?,?,?,?,?)",(batch_id,*row))
                    if fail_after == number:
                        raise RuntimeError("staged interruption")
                actual = con.execute(
                    "SELECT COUNT(*),COALESCE(SUM(qty*unit_price),0) FROM final WHERE batch_id=?",
                    (batch_id,)).fetchone()
                if actual != (len(good),expected_total):
                    raise RuntimeError("final control totals mismatch")
                con.execute("UPDATE batches SET status='PUBLISHED' WHERE batch_id=?",(batch_id,))
                finish(con,run_id,"SUCCEEDED",len(good),actual[0],"",clock)
            return "PUBLISHED", actual[0]
        except (sqlite3.Error, RuntimeError):
            with con:
                con.execute("UPDATE batches SET status='FAILED' WHERE batch_id=?",(batch_id,))
                remaining = con.execute("SELECT COUNT(*) FROM final WHERE batch_id=?",
                                        (batch_id,)).fetchone()[0]
                finish(con,run_id,"FAILED",0,remaining,"load/control failure",clock)
            raise
~~~

**First run:** Choose a new database path and preserve source.csv. In an interactive Python session:

~~~python
from pipeline import initialize, load_batch
initialize('practice.db')
print(load_batch('practice.db', 'source.csv', 'demo-v1'))
~~~

Use the capstone's supplied five-row source or DBE03's generated fixture. Headers must be order_id,qty,unit_price,service in that order. Quantity is positive and price non-negative; both use up to nine ASCII digits. Service spaces/case are normalized only in transformed values. The file/row limits keep this a small classroom exercise.

**Recovery contract:** Staging and attempt metadata commit first. Final inserts, control totals and publication state commit together. A staged interruption rolls back all final inserts; a retry with the same immutable batch ID/checksum starts from the retained staged input. A successfully published replay checks count/amount totals and inserts no new final rows.

**Preflight limits:** Unreadable/invalid-header/encoding/size inputs and a changed checksum under an existing batch ID are rejected before a loaded attempt is recorded; retain those failures in the caller's external run notes. A truly unavailable database may also prevent durable failure logging. The example does not provide crash-proof logging for every possible failure or an unattended scheduler. A logical staged interruption is not a power-loss test. Run this reference one attempt at a time: concurrent workers are not coordinated by a lease/lock protocol and are outside its verified scope.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Cron = pipeline design | Add state/validation/recovery. |
| Retry blindly appends duplicates | Use idempotent keys/upsert. |
| Success logged without row checks | Record metrics. |
| Failure swallowed | Fail visibly. |
| Secrets hard-coded in script/repo | Use environment/secret mechanism. |

## 12. Accessibility and low-resource alternatives

A paper/table simulation with run IDs and checkpoints is valid if scripting tools are unavailable.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| ETL/ELT reasoning | 5 |
| Stages/checkpoints | 5 |
| Validation | 5 |
| Observability | 5 |
| Idempotency | 5 |
| Recovery | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if retries duplicate data silently, failed validation still publishes results, or credentials are committed in source files.

## 14. Quick review
1. ETL versus ELT?
2. What is a checkpoint?
3. Why use run IDs?
4. What is idempotency?
5. What should logs include?
6. When should downstream publication stop?

### Review answers

1. ETL transforms before target load; ELT transforms after loading into the target.
2. A recorded successful state/commit boundary from which recovery is defined.
3. To distinguish attempts while retaining the immutable batch/source identity.
4. A replay creates no unintended additional logical data.
5. Batch/run identity, checksums, timestamps, counts, status, duration and safe error details.
6. When declared validation/control rules fail or the final state is uncertain.

### Targeted verification — 28 October 2026

The capstone's six local acceptance methods and forty-row fixture exercised strict rejection, staged failure/rollback, retry, replay and immutable checksum handling. Concurrent workers, real process crashes, unattended scheduling and durable preflight-error logging were not validated.

## 15. Next step

**Previous / related:** [DBE04: Permissions, Indexes, Backups and Migrations](DBE04.md)  
**Next:** [DBE-C: Validated Restartable Data Pipeline Capstone](DBE-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.