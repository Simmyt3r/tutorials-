# DBE-C: Database and Data Engineering Capstone — Build a Validated Restartable Pipeline

**Module ID:** DBE-C  
**Field:** DBE · Database Administration and Data Engineering  
**Prerequisites:** DBE01–DBE05  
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
flowchart LR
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

## 10. Completion

**Previous:** [DBE05: ETL/ELT Pipelines, Scheduling, Observability and Failure Recovery](DBE05.md)  
**Next:** Related DEV, DSC, cloud or analytics-engineering practice  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written DBE capstone with schema design, validated imports, permissions, backup/restore, restartable pipelines, failure drills, a 100-point rubric and explicit no-production-data constraints. Live learner/system validation remains pending.

## 11. Worked answer: validated restartable five-row import

**Synthetic illustration, not a database migration that has actually run.** A tiny fictional order source contains five input records with IDs 101–105. Four have valid integer quantities greater than zero; row 105 has quantity UNKNOWN. The loader requires quantity to be a positive integer and order IDs to be unique.

**Predicted first-run result:** 5 source rows, 4 accepted into staging/final tables, 1 quarantined with a recorded reason, 0 silently dropped. Published valid-ID set is {101,102,103,104}. If the same versioned batch is submitted again with an upsert keyed by (source_batch_id, order_id) or an equivalent idempotency strategy, the count remains **4**, not 8. The loader must not manufacture a quantity for row 105.

| Test | Expected | Observed |
| --- | --- | --- |
| First valid load | Four unique rows in final | NOT RUN |
| Invalid quantity | Row 105 quarantined, not published | NOT RUN |
| Repeat same batch | Four final rows, no duplicate | NOT RUN |
| Interrupted after two rows | Restart yields four final rows, no duplicate | NOT RUN |
| Restore backup | Known practice records recovered and compared | NOT RUN |

**Explanation:** Keeping every source record accounted for is more important than displaying a pleasing import percentage. A checkpoint or transactional commit boundary must have a documented meaning; retries require idempotency verification, not optimism. Limit the lab role to its actual needed permissions. A file called backup is not proof that restoration works until tested.

**Independent variation:** A second valid batch has IDs 106 and 107 but 107 duplicates a natural business key already present. The safe result is a defined quarantine or authorized update policy with an auditable reason, not a silent fifth or sixth duplicate.
