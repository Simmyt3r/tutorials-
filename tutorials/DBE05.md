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

## 15. Next step

**Previous / related:** [DBE04: Permissions, Indexes, Backups and Migrations](DBE04.md)  
**Next:** [DBE-C: Validated Restartable Data Pipeline Capstone](DBE-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.