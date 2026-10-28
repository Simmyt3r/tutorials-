# DEV05: Rollback Decisions, Disaster Recovery and Change Control

**Module ID:** DEV05  
**Track / level:** DEV · DevOps, DevSecOps and reliability · L4  
**Prerequisites:** [DEV04](DEV04.md), [DEV03](DEV03.md), [DBE04](DBE04.md)  
**Practical outcome:** Choose a safe rollback or fix-forward strategy, simulate a restore drill, document change approval and prove recovery with evidence.  
**Estimated time:** 3–5 hours with independent practice  
**Access:** Free local commands when tools are installed; a computer is recommended; paper alternative below. Provider download may require internet.  
**Safety:** Use authorized, disposable local labs, synthetic data, no production credentials, no unauthorized availability tests.  
**Status:** Written lesson with scoped local verification; container, platform and novice review pending  
**Last tested:** 28 October 2026, selected local Git/Python/HTTP/SQLite routes; see verification record. No independent learner or container execution claimed.

## 1. What you will learn

Choose a safe rollback or fix-forward strategy, simulate a restore drill, document change approval and prove recovery with evidence.

## 2. Map of the workflow

~~~mermaid
flowchart TD
  Detect[Failed release or recovery trigger] --> Stop[Stop rollout and preserve evidence]
  Stop --> Decide{Is rollback safe for data?}
  Decide -->|Yes| Revert[Restore approved known-good version]
  Decide -->|No| Forward[Review compatible fix-forward plan]
  Revert --> Test[Verify smoke checks and data integrity]
  Forward --> Test
  Test --> Review[Document incident and approved next change]
~~~

**Text alternative:** After a failed release, stop rollout and preserve evidence, choose a data-compatible rollback or reviewed fix-forward, verify the result and record the incident.

## 3. Key vocabulary

| Term | Meaning | Example |
| --- | --- | --- |
| Rollback | Return an application/service to a previous working version | A after broken B |
| Fix-forward | Restore service by applying a corrected new version | compatible patch C |
| RTO | Target maximum time to restore service | a planned objective, not a guarantee |
| RPO | Target maximum acceptable data loss in time | e.g. 15-minute objective |
| Change control | Review, approval and audit of operational changes | release record |
| Recovery drill | Controlled proof that restoration steps work | lab restore verification |

## 4. Why this matters

Rolling back code is not the same as rolling back **data**. An incompatible database migration can make an older application fail even when its binary is available. Good recovery plans define owners, evidence and safe fallback **before** things go wrong.

## 5. Guided lab: release A, faulty B, tested recovery

This is a **paper simulation** or local-only exercise. Reuse DEV03's static lab image if available; no production system is allowed.

1. **Baseline:** Record known-good release A, test output ("Release A"), configuration and expected response.
2. **Change request:** Record proposed B, purpose, risk, approver, test plan and rollback trigger.
3. **Failure injection (lab only):** Change page B to the wrong heading ("Release X"). Start B locally; smoke test expects "Release B", therefore **fails**.
4. **Contain:** Stop promoting B and preserve the actual test result.
5. **Recover:** Stop B and run the existing known-good A image (or restore A from an explicitly identified copy). Reopen the local page and confirm it shows "Release A".
6. **Verify:** Record HTTP reachability, correct version and any required data validation.
7. **Review:** Explain why B failed, identify missing release checks, and propose a follow-up test.

~~~text
Change ID: LAB-002
Service: disposable lesson site
Previous: A / known-good
Proposed: B / incorrect heading
Trigger: smoke test fails
Decision: stop B; return to A
Evidence: A displays "Release A" again
Approver: learner acting as lab operator
Unverified: no production system or real database was involved
~~~

Do not claim disaster recovery was tested if only a static image was restarted.

### Executable isolated backup and restore drill

Save as `restore_drill.py` and run `python restore_drill.py`. It uses a fresh temporary directory each time, synthetic bookings and SQLite's backup API. It never deletes a shared database. The restored database is a different file; losing booking B03 is intentional because it was added after the backup. An assertion failure stops the drill; do not run with `python -O`, which disables assertions.

```python
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
import tempfile
import time

with tempfile.TemporaryDirectory(prefix='dev05-') as folder:
    root = Path(folder)
    source = sqlite3.connect(root / 'live.db')
    source.execute('CREATE TABLE bookings(id TEXT PRIMARY KEY, slot TEXT NOT NULL)')
    source.executemany('INSERT INTO bookings VALUES (?,?)',
                       [('B01', '09:00'), ('B02', '10:00')])
    source.commit()
    backup_time = datetime.now(timezone.utc)
    with sqlite3.connect(root / 'backup.db') as backup:
        source.backup(backup)
    source.execute("INSERT INTO bookings VALUES ('B03','11:00')")
    source.commit()
    failure_time = datetime.now(timezone.utc)
    started = time.perf_counter()
    with sqlite3.connect(root / 'backup.db') as backup:
        with sqlite3.connect(root / 'restored.db') as restored:
            backup.backup(restored)
            assert restored.execute('PRAGMA integrity_check').fetchone() == ('ok',)
            rows = restored.execute('SELECT id,slot FROM bookings ORDER BY id').fetchall()
            assert rows == [('B01','09:00'), ('B02','10:00')]
            # A compatible old application can still read the expected column.
            assert restored.execute('SELECT slot FROM bookings WHERE id=?', ('B01',)).fetchone() == ('09:00',)
    source_rows = source.execute('SELECT id,slot FROM bookings ORDER BY id').fetchall()
    assert len(source_rows) == 3 and source_rows[-1] == ('B03','11:00')
    source.close()
    print('backup UTC:', backup_time.isoformat())
    print('simulated failure UTC:', failure_time.isoformat())
    print('restore-and-check seconds:', round(time.perf_counter() - started, 6))
    print('recovered rows:', rows)
    print('known post-backup loss: B03; original source still has three rows')
```

Expected: integrity and compatibility checks pass, two bookings recovered, the separate source remains three rows. Record actual elapsed time and timestamps; do not copy invented measurements. The printed interval measures this local restore/check segment, not full service RTO (detection, decision, deployment and observation are excluded). The backup timestamp marks this exercise's snapshot step, not proof of a scheduled production RPO. Identify B03 as known lost state in the restored copy and decide whether that would meet the fictional owner's stated objective.

Independent compatibility variation: in a new disposable copy rename `slot` to `starts_at`, then run A's `SELECT slot ...`. Expected: missing-column error. Stop blind code rollback; propose a tested compatibility column/view or reviewed fix-forward with read/write checks. A backup is not a license to silently discard writes made after its recovery point. The drill uses same-machine temporary files and deletes them on exit; it does not establish encrypted/off-device backup durability, concurrent-write recovery, disaster survival or end-to-end application availability. For a retained lab evidence pack, save the observed console output outside the temporary folder.

## 6. State and restore: a critical distinction

A stateful service may need a **separately verified** database backup. In an authorized disposable database:

- record backup version/time and an integrity check;
- restore to a **different** non-production database instance;
- compare a known set of rows/counts/constraints;
- test application compatibility before claiming recovery;
- record actual elapsed time and observed recovery point.

**RPO** is a data-loss objective; **RTO** is a service-restoration objective. Neither is automatically achieved merely because a backup job completed.

## 7. Independent task

A fictional booking app deploys B with a database column renamed. Old release A expects the old column. Decide whether blindly rolling back A is safe. Write a change request, compatibility path, five smoke checks, and a 10-minute incident timeline **labelled simulation**.

## 8. Model answer

Blind rollback is unsafe because A may depend on a column that no longer exists. A compatible, reviewed forward fix or a tested reversible database migration may be necessary. The change record should state: change ID, scope, dependencies, approver, evidence, trigger, decision, operator, verification and lessons. Test booking read/write, duplicate retries, health, authorization and backup integrity in an isolated environment.

## 9. Common mistakes

| Mistake | Safe correction |
| --- | --- |
| "Redeploy old code" treated as full rollback | Check schema and state compatibility first |
| Backup file accepted without test | Restore to isolated environment and verify |
| Incident notes rely on memory only | Record timestamped evidence and decisions |
| Recovery drill run on shared live services | Do not run without explicit permission, safeguards and change approval |
| Unknown RTO/RPO | Define measurable objectives with owners and limitations |

## 10. Mini-project: release rehearsal

Build a one-page change-control pack for a fictional local clinic appointment demonstration using **synthetic records only**. Include a risk table, approvals, contingency plan, staged test, recovery evidence and accessibility-related impact.

## 11. Knowledge check with answers

1. **Can data change make code rollback fail?** Yes, through schema/API incompatibility.
2. **What is RTO?** Maximum target time to restore service.
3. **What is RPO?** Maximum target age of recoverable data/data loss.
4. **Does a scheduled backup equal recovery proof?** No.
5. **Why preserve a failed smoke test?** It supports diagnosis and audit.

## 12. Offline alternative

Use two labelled paper releases and a fictional booking table. Mark all measurements **simulated** rather than observed.

## 13. Assessment rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains the concept and boundary | 5 |
| Follows the guided task or accurate simulation | 5 |
| Repeats independently with changed data | 5 |
| Records valid observable evidence | 5 |
| Diagnoses mistakes and outlines recovery | 5 |
| Handles safety, privacy and communication | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30; **critical condition:** never mark mastery if it relies on fabricated execution/restore evidence or unsafe access. Accessible paper reasoning may demonstrate concepts but cannot prove successful live deployment or restoration.

## 14. Recap and onward path

**Previously:** [DEV04](DEV04.md), [DEV03](DEV03.md), [DBE04](DBE04.md)  
**Next:** [DEV-C](DEV-C.md)  
**Capstone:** [DEV-C](DEV-C.md) (requires all DEV01–DEV05)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Further reading:**
- [GitHub Actions and workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Docker official documentation](https://docs.docker.com/)
- [Python standard library](https://docs.python.org/3/library/)

**Author verification:** See the scoped verification record below. Independent novice/platform validation remains pending.



**Verification record (28 October 2026):** Executed local Git tagging, placeholder ignore checks and heading-change revert; five strict calculator tests plus a deliberately failing assertion; ZIP rebuild equality, unpacked tests and dirty-source build refusal; loopback HTTP A/B markers, wrong-marker and stopped-server failures; and the isolated SQLite integrity/row/compatibility restore drill. Checked supplied metric arithmetic, Python syntax and Markdown fences. Docker is unavailable in the verification environment: image build/run, container networking, hosted Actions execution, independent novice use and cross-platform behavior remain unverified. The local HTTP route is not container evidence.
