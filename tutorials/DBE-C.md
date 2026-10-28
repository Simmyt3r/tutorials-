# DBE-C: Database and Data Engineering Capstone — Build a Validated Restartable Pipeline

**Module ID:** DBE-C  
**Field:** DBE · Database Administration and Data Engineering  
**Prerequisites:** [DBE01](DBE01.md), [DBE02](DBE02.md), [DBE03](DBE03.md), [DBE04](DBE04.md), [DBE05](DBE05.md)  
**Assessment type:** Practical local pipeline + recovery evidence  
**Estimated time:** 6–12 hours  
**Outcome:** Move a small public or synthetic dataset through a relational, validated, restartable pipeline with staging, permissions, backup/restore evidence, observability and controlled failure recovery  
**Tools:** Local database, SQL/scripts/spreadsheet tooling and simple scheduler simulation  
**Safety:** Synthetic/public-safe data only. No production systems, real secrets or destructive changes to valuable databases.  
**Status:** Complete written capstone specification; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> The pipeline is not complete because the final table contains rows. It is complete when you can explain where they came from, why they are valid, and what happens when the run dies halfway through.

## 1. Scenario

Build a small recurring pipeline for one dataset such as:

- daily fictional shop orders;
- weekly training attendance;
- public weather observations;
- synthetic farm visits;
- public transport/service records.

## 2. Required architecture

~~~mermaid
flowchart TD
    Source[Versioned source batch] --> Stage[Staging]
    Stage --> Validate[Quality validation]
    Validate --> Transform[Transform]
    Transform --> Final[Relational final tables]
    Final --> Publish[Approved downstream output]
    Validate --> Reject[Quarantine failures]
~~~

**Text alternative:** Each versioned source batch enters staging, is validated, transformed and loaded into relational final tables before approved publication. Failed rows or batches go to quarantine rather than silently disappearing.

## 3. Required database design

Include:

- entity/key model;
- relationships;
- constraints;
- at least one justified index;
- role/privilege matrix;
- migration history;
- backup/restore evidence.

## 4. Required pipeline behavior

Every run needs:

- run ID;
- source identity/checksum or equivalent;
- start/end timestamps;
- source/stage/final/reject counts;
- validation status;
- retry/recovery state;
- error message where relevant.

## 5. Failure drill

Intentionally stage at least two safe failures:

1. one bad-data/validation failure;
2. one interruption after an intermediate stage.

The pipeline must not publish bad/incomplete data. Demonstrate recovery without silent duplicates.

## 6. Recovery flow

~~~mermaid
flowchart TD
    Run[Pipeline run] --> Check{Validation passes?}
    Check -->|No| Quarantine[Quarantine batch/rows and stop publish]
    Check -->|Yes| Load[Load final tables]
    Load --> Fail{Interrupted?}
    Fail -->|Yes| Checkpoint[Inspect checkpoint and existing state]
    Checkpoint --> Retry[Retry idempotently]
    Retry --> Verify[Verify counts keys and totals]
    Fail -->|No| Verify
    Verify --> Publish[Publish and record success]
~~~

**Text alternative:** Validation failures are quarantined and publication stops. If a valid run is interrupted, inspect checkpoints and current state, retry idempotently, verify counts/keys/totals and only then publish.

## 7. Required deliverables

- Schema/ER diagram
- DDL/migrations
- Synthetic/public source data
- Staging/import process
- Transformation logic
- Validation rules
- Quarantine evidence
- Role/permission plan
- Index rationale
- Backup and restore test
- Pipeline/run log
- Two failure drills
- Idempotent retry evidence
- Reproduction README
- Limitations

## 8. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| Schema, keys and constraints | 15 |
| Import/staging/transforms | 15 |
| Validation and quarantine | 15 |
| Permissions/index/migrations | 10 |
| Backup/restore | 10 |
| Observability/run state | 10 |
| Failure recovery/idempotency | 15 |
| Documentation/reproducibility | 10 |
| **Total** | **100** |

**Suggested mastery:** 75/100 with all critical conditions passed.

## 9. Critical conditions

Do not pass if:

- source records disappear without accounting;
- invalid rows are invented/corrected without evidence;
- routine app access requires unrestricted administrator privileges;
- a backup is claimed verified without restore evidence;
- failed validation still publishes downstream data;
- retry creates silent duplicates;
- real secrets or valuable production data are used.

## 10. Complete strict-batch capstone pack

This capstone uses the **strict whole-batch** policy from [DBE05](DBE05.md): any rejected record blocks final publication. A separately authorized partial-load system is possible, but is not the contract here.

Save the following as source.csv:

~~~csv
order_id,qty,unit_price,service
101,2,100,Printing
102,1,200,Binding
103,3,100,Printing
104,4,50,Scanning
105,UNKNOWN,300,Binding
~~~

**Predicted first attempt:** 5 staged source records; 4 valid and 1 rejected; **0 final/published records**. The valid-subset amount 900 is a diagnostic control total, not published revenue. Keep row 105 and its reason.

**Supplied correction note:** In this fictional pack only, receipt S105 confirms quantity 1. Save a corrected source as a new version, retain the original, and use a **new batch ID**. The repaired batch has 5 valid records and total **1200**. Do not manufacture quantity 1 without that note.

Use pipeline.py from DBE05 and backup_demo.py from DBE04 in the capstone folder. Initialize a new database once. Retrying the same published batch/checksum leaves 5 final rows, not 10; changing bytes under an existing batch ID is rejected. A different version is a snapshot, not automatically an additional set of business orders to add to a report.

### Runnable capstone acceptance suite

Save as test_pipeline.py beside those two modules. Run python -m unittest -v. Every test uses temporary synthetic files.

~~~python
import csv
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest
from pipeline import initialize, load_batch, connect_existing
from backup_demo import snapshot

class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.db = self.root / "practice.db"
        self.source = self.root / "source.csv"
        initialize(self.db)
        self.rows = [
            ["101","2","100","Printing"],
            ["102","1","200","Binding"],
            ["103","3","100","Printing"],
            ["104","4","50","Scanning"],
            ["105","1","300","Binding"]]
        self.write(self.rows)

    def write(self, rows):
        with self.source.open("w",newline="",encoding="utf-8") as fh:
            writer = csv.writer(fh)
            writer.writerow(["order_id","qty","unit_price","service"])
            writer.writerows(rows)

    def query(self, sql, values=()):
        with closing(connect_existing(self.db)) as con:
            return con.execute(sql,values).fetchall()

    def test_invalid_batch_is_not_published(self):
        self.rows[-1][1] = "UNKNOWN"
        self.write(self.rows)
        raw = self.source.read_bytes()
        self.assertEqual(load_batch(self.db,self.source,"bad-v1"),
                         ("VALIDATION_FAILED",0))
        self.assertEqual(self.query("SELECT COUNT(*) FROM stage")[0][0],5)
        self.assertEqual(self.query("SELECT accepted,rejected FROM runs")[0],(4,1))
        self.assertEqual(self.query("SELECT COUNT(*) FROM final")[0][0],0)
        self.assertEqual(self.source.read_bytes(),raw)

    def test_publish_replay_and_changed_checksum(self):
        self.assertEqual(load_batch(self.db,self.source,"good-v1"),("PUBLISHED",5))
        self.assertEqual(load_batch(self.db,self.source,"good-v1"),("REPLAYED",5))
        self.assertEqual(self.query(
            "SELECT COUNT(*),SUM(qty*unit_price) FROM final")[0],(5,1200))
        self.rows[0][1] = "9"
        self.write(self.rows)
        with self.assertRaises(ValueError):
            load_batch(self.db,self.source,"good-v1")
        self.assertEqual(self.query("SELECT COUNT(*) FROM final")[0][0],5)

    def test_interruption_rolls_back_and_retry_recovers(self):
        with self.assertRaises(RuntimeError):
            load_batch(self.db,self.source,"retry-v1",fail_after=2)
        self.assertEqual(self.query("SELECT COUNT(*) FROM final")[0][0],0)
        self.assertEqual(self.query("SELECT status FROM runs")[0][0],"FAILED")
        self.assertEqual(self.query("SELECT COUNT(*) FROM stage")[0][0],5)
        self.assertEqual(load_batch(self.db,self.source,"retry-v1"),("PUBLISHED",5))

    def test_duplicates_and_extra_fields(self):
        self.rows[1][0] = "101"
        self.write(self.rows)
        self.assertEqual(load_batch(self.db,self.source,"dup-v1"),("VALIDATION_FAILED",0))
        self.assertEqual(self.query(
            "SELECT accepted,rejected FROM runs WHERE batch_id='dup-v1'")[0],(3,2))
        self.rows[0].append("extra")
        self.write(self.rows)
        self.assertEqual(load_batch(self.db,self.source,"shape-v1"),("VALIDATION_FAILED",0))
        self.assertEqual(self.query("SELECT COUNT(*) FROM final")[0][0],0)

    def test_backup_restore_and_migration(self):
        load_batch(self.db,self.source,"good-v1")
        backup, restored = self.root/"backup.db", self.root/"restored.db"
        snapshot(self.db,backup)
        snapshot(backup,restored)
        with closing(sqlite3.connect(restored)) as con:
            self.assertEqual(con.execute("PRAGMA integrity_check").fetchone()[0],"ok")
            with closing(connect_existing(self.db)) as original:
                self.assertEqual(list(original.iterdump()),list(con.iterdump()))
            self.assertEqual(con.execute(
                "SELECT COUNT(*),SUM(qty*unit_price) FROM final").fetchone(),(5,1200))
        before = self.query("SELECT * FROM final ORDER BY batch_id,order_id")
        with closing(connect_existing(self.db)) as con, con:
            con.execute("ALTER TABLE final ADD COLUMN note TEXT")
            con.execute("INSERT INTO schema_migrations VALUES (?,?)",
                        (2,"Add optional note"))
        after = self.query("SELECT batch_id,order_id,qty,unit_price,service FROM final "
                           "ORDER BY batch_id,order_id")
        self.assertEqual(before,after)
        with self.assertRaises(FileExistsError):
            snapshot(self.db,backup)

    def test_readonly_and_foreign_key_enforcement(self):
        load_batch(self.db,self.source,"good-v1")
        with closing(sqlite3.connect(self.db.resolve().as_uri()+"?mode=ro",
                                     uri=True)) as con:
            with self.assertRaises(sqlite3.OperationalError):
                con.execute("UPDATE final SET qty=99")
        with closing(connect_existing(self.db)) as con, con:
            with self.assertRaises(sqlite3.IntegrityError):
                con.execute("INSERT INTO final VALUES (?,?,?,?,?)",
                            ("unknown-batch","X",1,1,"Printing"))

if __name__ == "__main__":
    unittest.main()
~~~

There are **six test methods**. They check logical controlled failures, not actual power loss. Retain actual command/output/environment, snapshot identity and known limitations. For a complete restore review, compare required rows, schema, indexes, relationships and run history—not only the two control totals used here.

### Roles, scheduling and independent variation

The SQLite route demonstrates foreign-key enforcement, a read-only connection and a proposed privilege matrix; it does not implement PostgreSQL/MySQL user roles. Record native multi-user role checks as pending or use an authorized disposable engine that supports them. The reference runs on demand; a written daily schedule is not an installed scheduler.

For an independent attendance pipeline, declare its own keys, required fields, duplicate policy and validation rules. Add a batch with a natural-business-key collision: either quarantine it or apply an explicitly authorized correction/version policy. A new batch ID alone must not be used to hide double-counting in downstream reporting.

**Release decision:** Existing 75/100 and critical conditions apply. Missing restore or publication/failure evidence remains pending regardless of total score. The reference is a worked starting point; copied code without an independently explained adaptation is not a completed capstone.

## 11. Knowledge check and answers

1. **Why does the first five-row source publish zero?** This capstone's strict policy blocks the whole batch when any required row is invalid.
2. **How does a source correction differ from a retry?** A correction has new versioned bytes/checksum and a new batch identity; a retry uses the same immutable source.
3. **Why store stage data before final loading?** To retain source/rejection evidence while final changes can roll back.
4. **What did the staged interruption test establish?** In the tested environment, partial final inserts rolled back and a retry produced the intended unique snapshot.
5. **Does a same-device restored copy establish off-device recovery?** No; storage independence, retention and broader disaster recovery need separate verification.
6. **Does the SQLite read-only test validate all role policies?** No; it tests that connection's write denial, not a multi-user authentication/privilege system.

### Targeted verification — 28 October 2026

All six supplied acceptance methods ran under Python 3.12.14 / SQLite 3.53.1, including a full logical backup/restore dump comparison before migration. Independent adaptation, native multi-user permissions, external storage recovery, concurrency and classroom validation remain pending.

## 12. Completion and next practice

Retain the actual evidence packet, not only a passing test count. Check the original 100-point rubric, pending operational requirements and independent adaptation before marking the course gate complete.

**Previous:** [DBE05](DBE05.md)  
**Next:** Choose relevant [DEV01](DEV01.md), [DSC01](DSC01.md) or DBE-T tool practice after checking its prerequisites.  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Editorial status:** Worked reference and acceptance suite supplied; independent novice, multi-user engine, concurrent-worker and crash-recovery validation remain separate.
