# NET-C: Capstone: Plan, Deploy and Recover a Safe Sample Service

**Module ID:** NET-C  
**Track:** Networking, Cloud and Operations · Level 4 capstone  
**Prerequisites:** [NET01](NET01.md), [NET02](NET02.md), [NET03](NET03.md), [NET04](NET04.md), [NET05](NET05.md)  
**Outcome:** Explain and perform safe, repeatable networking and infrastructure tasks using fictional or authorized practice systems.  
**Time:** 8–12 hours  
**Status:** Written tutorial authored; classroom and real infrastructure execution pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart LR
 A[Scope and diagram]-->B[Source and safety plan]
 B-->C[Backup and deploy]
 C-->D[Health and permissions test]
 D-->E[Simulate failure]
 E-->F[Rollback/restore and report]
~~~

**Text description:** Begin with a permitted client or practice project, identify responsible components, make only scoped changes, verify failures/results and retain a recovery path.

## 3. Beginner vocabulary

**Capstone** integrates independently learned concepts. **Service map** shows client, domain, server and storage. **Runbook** specifies actions under normal/failure conditions. **Acceptance gate** is measurable release criterion. **Recovery drill** attempts an actual return to known state.

## 4. Guided practical from zero

1. Define fictional **Study Note Portal** with three public static lessons and one invented checklist file. Do not build real account/payments/identity collection in this capstone.
2. Draw phone/browser → DNS → TLS-protected host → static page/data. Mark who owns each component, expected failures and whether user can access offline material.
3. Create local directory structure including index.html, lessons/, sample-data.json, README.md and TESTS.md. If no code editor available, design exact structure and file contents on paper.
4. Define content of three invented lessons with clear headings, printable text and no third-party unlicensed media.
5. Put source in disposable Git repository with first commit and a reviewable tiny later change. Check no private passwords or .env values enter version control.
6. Draft deployment route: local static server first; optional approved static host if accounts available. HTTPS and domain setup are provider-specific and must be genuinely observed.
7. Make a backup: copy and/or version source and sample JSON to an authorized separate location; document access, restoration steps, retention and owner. Do not say backup "works" unless a restore was actually performed.
8. Prepare eight tests: home loads, all links work, sample data correct, phone width, keyboard nav, no credential leak, offline behavior explicitly supported or not, and restore drill. Record PASS/FAIL/NOT RUN.
9. Run a simulated deployment fault: broken link in v2. Test that failure and restore previous working copy or Git commit; compare contents to baseline. A code-only rollback cannot guarantee database repair if one existed.
10. Write hypothetical recovery goals RPO 24h and RTO 4h with explicit caveat they are illustrative targets. Measure actual drill separately.
11. Produce runbook: how to start/stop, inspect logs, communicate error, roll back, recover data and record decision.
12. Deliver original source (if built), diagram and text alternative, test log, backups/restore evidence, security/rights note and a five-minute beginner demo. Separate authored, run and pending work honestly.

## 5. Guided variation

During drill, the website works but sample-data.json is missing after rollback. Explain why code health and data restoration are separate tests.

## 6. Independent challenge

Build or fully plan an accessible, three-page public practice portal and complete a 10-test release/recovery protocol, including two controlled failure cases, permission map and explicit evidence status.

**Deliver:** Network/process diagram with text alternative, safe commands or procedural details, actual-or-simulated findings, rights/security check and reproducible acceptance-test register.

## 7. Model solution and verification

Successful implementation requires a functioning service **and** independently observed recovery. A paper capstone can earn architecture marks but not operational deployment/recovery marks.

## 8. Faults and troubleshooting

Production site used accidentally → stop; secrets exposed → rotate; restore copies corrupted file → verify comparison; no rollback owner → assign; only screenshot → insufficient actual run evidence.

## 9. Five questions with answers

What is DNS? Name lookup. Is restore automatically proved by backup? No. What does CI check? Declared tests. Is simulated RTO measured uptime? No. Should demo contain private data? No.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Correct architecture and scope | 15 |
| Security and permissions | 20 |
| Repeatable source and deployment | 20 |
| Backup/rollback and observed tests | 20 |
| Accessibility and explanations | 15 |
| Evidence honesty and communication | 10 |
| **Total** | **100** |

**Suggested mastery:** 80/100. Written design work must not be misreported as an operationally deployed, tested service.

## 11. Offline and low-resource route

Draw topology and labelled sample files without connecting to any network. Use printed command/output examples and include a text alternative for the diagram. Record NOT RUN for actual terminal/deployment tests.

## 12. Progression and sources

**Next:** [NET-T01](NET-T01.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works

**Verification boundary:** Software provider changes and operating-system-specific behavior require supervised real tests before institutional release.
