# NET03: Servers, Hosting Choices, Cloud Costs and Secure Configuration

**Module ID:** NET03  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [NET02](NET02.md), [F11](F11.md)  
**Outcome:** Choose a hosting design for stated requirements, calculate fixed/variable fictional costs and separate public configuration from private operator material.  
**Time:** 3–6 hours  
**Status:** Written tutorial with scoped local checks; classroom, Windows, browser and real infrastructure validation pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart TD
 A[Define service demand]-->B[Compare hosting options]
 B-->C[Estimate resource costs]
 C-->D[Plan secure config]
 D-->E[Deploy only to authorized lab]
 E-->F[Document ownership]
~~~

**Text description:** Define service demand, compare hosting designs, estimate costs, plan secure configuration, deploy only if authorized and record operational ownership.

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

### Hosting decision cards and variable-cost check

These are invented option characteristics for comparison, not current provider offers or prices. Requirements: three public lessons, 500 visits/month assumed, no logins or private submissions, one learner maintains content, offline copies desirable.

| Option | Maintenance / fit | Check before any real selection |
| --- | --- | --- |
| Static hosting | publishes files; no application runtime needed | terms, domain/TLS support, transfer limits, deletion/export path |
| Managed application platform | runtime managed partly by provider; useful if a backend is later justified | runtime support, data protection, usage metering and restore responsibilities |
| VPS | full OS/runtime administration needed; excessive for this public-file scope | patch owner, firewall/access, backups, billing and recovery capacity |

Worked decision: choose a static **design** because files meet the stated need. This does not select a real vendor or authorize spending/deployment. Public config: site title and public base URL. Private operator material: access token, account recovery information and any future database password; keep it outside the published directory and Git. An environment variable is not automatically secret if a frontend build embeds it into browser code.

Cost scenario: fixed fictional costs remain ₦4,000. Included transfer is 10 GB/month; excess costs ₦100/GB, measured in whole GB for this exercise. At 25 GB, excess is 15 GB, surcharge ₦1,500, total ₦5,500, a 37.5% increase. At 8 GB, surcharge is zero and total remains ₦4,000. These rates are teaching inputs, not market quotes. Define owner and alerts at ₦4,500 and ₦5,000. A billing **alert** merely notifies; it is not necessarily an enforced cap and cannot guarantee no overrun. State what action follows each alert and whether a provider actually supports hard limits before relying on one.

Failure plan: expired domain → renewal owner verifies account/records; lost operator account → documented recovery route and alternate authorized owner; provider outage → approved static export and alternate deployment plan; accidental deletion → separately checked restore. None is solved by a cost table alone. Re-estimate if authentication/private data enters scope; do not reuse static-only assumptions.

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



**Scoped verification (28 October 2026):** Executed supplied subnet calculations, Bash file copy/rename/compare and named-file cleanup, JSON restore plus changed-backup failure, portal generation/overwrite refusal, link/data/public-inventory checks, local HTTP responses and broken-link 404, separate-tree byte comparison and post-restore HTTP checks, and Git stage/branch/commit/revert. Checked fictional cost arithmetic, Python syntax and Markdown fences. Windows/PowerShell, browser layout/keyboard/accessibility, real DNS/TLS/router/cloud behavior, independent backup storage and learner handoff remain unverified. Local HTTP/content recovery is not production deployment or full RPO/RTO evidence.
