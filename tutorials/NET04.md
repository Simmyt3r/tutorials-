# NET04: Backups, Deployment Monitoring and Troubleshooting

**Module ID:** NET04  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [NET03](NET03.md), [DEV04](DEV04.md)  
**Outcome:** Explain and perform safe, repeatable networking and infrastructure tasks using fictional or authorized practice systems.  
**Time:** 3–6 hours  
**Status:** Written tutorial authored; classroom and real infrastructure execution pending.  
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

**Text description:** Begin with a permitted client or practice project, identify responsible components, make only scoped changes, verify failures/results and retain a recovery path.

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
