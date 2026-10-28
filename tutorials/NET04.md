# NET04: Backups, Deployment Monitoring and Troubleshooting

**Module ID:** NET04  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [NET03](NET03.md), [DEV04](DEV04.md)  
**Outcome:** Restore supplied synthetic JSON to a separate path, verify exact content and distinguish file recovery from service/RPO/RTO evidence.  
**Time:** 3–6 hours  
**Status:** Written tutorial with scoped local checks; classroom, Windows, browser and real infrastructure validation pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart TD
 A[Approved small release]-->B[Backup verified data]
 B-->C[Deploy version]
 C-->D[Health and error tests]
 D-->E{Working?}
 E-->|No|F[Rollback and restore]
 E-->|Yes|G[Monitor and document]
~~~

**Text description:** Verify recovery inputs before the release, deploy the approved version, check health/content and either investigate a compatible rollback/restore or continue monitoring.

## 3. Beginner vocabulary

**Backup** is recoverable data copy; **restore** proves ability to recover; **RPO** is maximum tolerable data loss; **RTO** is restoration-time target; **health check** tests expected service behavior; **incident** is meaningful service failure; **rollback** reverses release.

## 4. Guided practical from zero

1. Work with an invented static tutorial website and small 3-row synthetic JSON file. Never deploy changes to a real site without owner approval and recovery plan.
2. Identify assets: public HTML/CSS, source Git repo, runtime config and optional private state. A source repository alone is not automatically a complete database backup.
3. Draft backup inventory with owner, where held, encryption/access, retention and restore test date. Make **two independent** permitted copies of the synthetic 3-row data for a paper demonstration.
4. Explain RPO/RTO via scenario: hypothetical RPO 24 hours means up to one day of data loss might be tolerated; RTO 4 hours is a target to restore function, not a guaranteed recovery unless tested.
5. Write release checklist: change ticket, reviewed code, test pass, backup verification, deployment owner, version number, maintenance communication and rollback procedure.
6. Define three health checks: homepage returns content and non-error status; tutorial link opens; practice JSON is correct and private records are not exposed.
7. Simulate incident: new release shows 500 error. Triage application status, logs, deployment ID and recent changes; do not repeatedly deploy unrelated guesses.
8. Define rollback to last known-good version, followed by health checks and data integrity confirmation. Rolling back application code may not undo incompatible schema migrations.
9. Show manual restore drill of dummy text: remove local practice copy then recreate from backup and compare contents/checksum if available. Mark simulated when not actually done.
10. Prepare incident report timeline with detection, impact, containment, repair, restored status and prevention. Do not claim RPO/RTO achieved without measured recovery.
11. Include access review and budget alerts; logging must avoid passwords and unnecessary student information.

### Supplied three-row data and executable restore

Use this explicitly **public synthetic** file as `sample-data.json`; do not put any private records in the served folder.

```json
[{"id":"L01","title":"Networks"},{"id":"L02","title":"Files"},{"id":"L03","title":"Recovery"}]
```

Save the Python below as `restore_json.py` outside any served directory and run `python restore_json.py`. It creates a fresh temporary lab, uses three-row JSON, changes only its disposable live copy, and restores to a separate path without destroying failure evidence. Run without `-O` because assertions are instructional checks.

```python
import hashlib
import json
from pathlib import Path
import tempfile
import time

with tempfile.TemporaryDirectory(prefix='net04-') as folder:
    root = Path(folder)
    expected = [{'id':'L01','title':'Networks'}, {'id':'L02','title':'Files'},
                {'id':'L03','title':'Recovery'}]
    live = root / 'live.json'
    backup = root / 'backup.json'
    restored = root / 'restored.json'
    live.write_text(json.dumps(expected), encoding='utf-8')
    original = live.read_bytes()
    backup.write_bytes(original)
    digest = hashlib.sha256(original).hexdigest()
    live.write_text('[]', encoding='utf-8')
    started = time.perf_counter()
    restored.write_bytes(backup.read_bytes())
    assert hashlib.sha256(restored.read_bytes()).hexdigest() == digest
    assert json.loads(restored.read_text(encoding='utf-8')) == expected
    assert json.loads(live.read_text(encoding='utf-8')) == []
    print('restored three expected rows; changed live copy retained')
    print('restore-and-check seconds:', time.perf_counter() - started)
    print('SHA-256:', digest)
```

Expected: three exact recovered rows and an unchanged failure copy. Change the backup bytes to `b'[]'` just before restoration and confirm failure; a readable JSON file alone is insufficient. Save actual console output outside the temporary folder, which is removed on exit. This is same-machine content recovery, not two independent disaster-resistant copies, encrypted storage, RPO compliance or full-service RTO. The measured interval excludes detection, approval and service redeployment.

Health evidence card: homepage HTTP 200 with wrong release marker → wrong version, not a pass; homepage 200 but JSON missing → partial service failure; JSON parses but has two rows → content check failure; no monitoring records → unknown health, not zero errors. Use [NET-C's starter and checker](NET-C.md) for a concrete local HTTP route. Never conclude restored service from file-copy success alone.

## 5. Guided variation

A restore was planned but never exercised. Can a backup be declared reliable? Only conditionally; schedule/perform restore test before such a claim.

## 6. Independent challenge

Create recovery plan for a fictional three-page website with dummy data, including backup inventory, proposed RPO 12h, RTO 2h, error detection, rollback and a six-test evidence table.

**Deliver:** Network/process diagram with text alternative, safe commands or procedural details, actual-or-simulated findings, rights/security check and reproducible acceptance-test register.

## 7. Model solution and verification

RPO describes tolerated loss, RTO restoration target. Backup plans and uptime status do not prove an actual successful restore or incident recovery.

## 8. Faults and troubleshooting

Backup cannot be located → inventory ownership; code rollback with migrated DB → test compatibility; monitoring silent → alerts; secret in logs → redact/rotate.

## 9. Five questions with answers

What does RPO limit? Data loss window. RTO? Restore time target. Does backup equal tested restore? No. Can code rollback reverse DB schema? Not necessarily. Are health checks necessary? Yes.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Core principles and vocabulary | 5 |
| Guided task or labelled simulation | 5 |
| Independent changed-data task | 5 |
| Correct diagnostic/evidence | 5 |
| Safe recovery and rights | 5 |
| Plain language and accessible diagram | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Written design work must not be misreported as an operationally deployed, tested service.

## 11. Offline and low-resource route

Draw topology and labelled sample files without connecting to any network. Use printed command/output examples and include a text alternative for the diagram. Record NOT RUN for actual terminal/deployment tests.

## 12. Progression and sources

**Next:** [NET05](NET05.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://docs.github.com/en/actions

**Verification boundary:** Software provider changes and operating-system-specific behavior require supervised real tests before institutional release.



**Scoped verification (28 October 2026):** Executed supplied subnet calculations, Bash file copy/rename/compare and named-file cleanup, JSON restore plus changed-backup failure, portal generation/overwrite refusal, link/data/public-inventory checks, local HTTP responses and broken-link 404, separate-tree byte comparison and post-restore HTTP checks, and Git stage/branch/commit/revert. Checked fictional cost arithmetic, Python syntax and Markdown fences. Windows/PowerShell, browser layout/keyboard/accessibility, real DNS/TLS/router/cloud behavior, independent backup storage and learner handoff remain unverified. Local HTTP/content recovery is not production deployment or full RPO/RTO evidence.
