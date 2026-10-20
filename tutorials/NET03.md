# NET03: Servers, Hosting Choices, Cloud Costs and Secure Configuration

**Module ID:** NET03  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [NET02](NET02.md), [F11](F11.md)  
**Outcome:** Explain and perform safe, repeatable networking and infrastructure tasks using fictional or authorized practice systems.  
**Time:** 3–6 hours  
**Status:** Written tutorial authored; classroom and real infrastructure execution pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart LR
 A[Define service demand]-->B[Compare hosting options]
 B-->C[Estimate resource costs]
 C-->D[Plan secure config]
 D-->E[Deploy only to authorized lab]
 E-->F[Document ownership]
~~~

**Text description:** Begin with a permitted client or practice project, identify responsible components, make only scoped changes, verify failures/results and retain a recovery path.

## 3. Beginner vocabulary

**Hosting** is where app runs; **domain** is human-facing name; **DNS** maps records; **serverless** runs managed functions; **VPS** is virtual server; **quota** limits usage; **secrets** are authentication keys; **environment variable** supplies configuration.

## 4. Guided practical from zero

1. Use invented service: static site with three beginner lessons and optional private request form. Do not use production university credentials.
2. Make comparison table of static hosting, shared hosting, managed serverless backend and VPS for update responsibility, application runtime, backup, security patching, variable costs and scaling.
3. State data types: public static pages can be widely cached; private forms require authentication, approved data retention, safe storage and permission review. Do not add a database without a need.
4. Build fictional monthly cost model: domain allocation ₦1,000, hosting ₦2,000, backups ₦500, monitoring ₦500, total **₦4,000**. These are practice figures, not current provider quotes or exchange rates.
5. Discuss variable billing: transfer, requests, compute duration, databases, logs, storage and overage thresholds. A "free" tier may be subject to eligibility/limits and change; verify provider terms before selection.
6. Sketch config with public BASE_URL and private DB_PASSWORD placeholders. Explain secrets must never be embedded in public JavaScript, committed to Git, screenshots or pasted into public issue logs.
7. Identify DNS change and HTTPS configuration as separate operations. Domain registration does not automatically deploy the app or enable valid TLS certificate.
8. Write minimum operations plan: owner, access permissions, backup and restore test, deployment log, billing cap/alert and how to revoke team access.
9. Evaluate single-point failures: lost account, database misconfiguration, expired domain, provider outage and accidental deletion. Define recovery responsibility for each.
10. Present reasoned choice: use static hosting for public written lessons; delay user account/database features until security, privacy and support processes are ready.

## 5. Guided variation

Cost rises from ₦4,000 to ₦5,500 due to hypothetical storage overage. Calculate difference ₦1,500 and flag the missing alert/control.

## 6. Independent challenge

Choose hosting for a fictional five-page tutorial portal; prepare three-option comparison, monthly fictional budget, private/public config map and four failure plans.

**Deliver:** Network/process diagram with text alternative, safe commands or procedural details, actual-or-simulated findings, rights/security check and reproducible acceptance-test register.

## 7. Model solution and verification

Practice sum ₦1,000 + ₦2,000 + ₦500 + ₦500 = ₦4,000. Actual provider pricing is unknown until checked and cannot be asserted from toy model.

## 8. Faults and troubleshooting

Secrets in Git → remove/rotate; price quoted without provider → label sample; free tier seen as unlimited → inspect quotas; DNS mistaken for server → separate layers.

## 9. Five questions with answers

What is VPS? Virtual server. Can public JS contain DB password? No. Does domain purchase equal deployment? No. What is bill cap? Spending guardrail. Total fictional cost? ₦4,000.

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

**Next:** [NET04](NET04.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works

**Verification boundary:** Software provider changes and operating-system-specific behavior require supervised real tests before institutional release.
