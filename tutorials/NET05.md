# NET05: Git, Automation and Safe DevOps for Beginners

**Module ID:** NET05  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [NET04](NET04.md), [DEV01](DEV01.md)  
**Outcome:** Explain and perform safe, repeatable networking and infrastructure tasks using fictional or authorized practice systems.  
**Time:** 3–6 hours  
**Status:** Written tutorial authored; classroom and real infrastructure execution pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart LR
 A[Small source change]-->B[Local Git commit]
 B-->C[Review diff and tests]
 C-->D[CI check]
 D-->E[Authorized release]
 E-->F[Log, monitor and revert]
~~~

**Text description:** Begin with a permitted client or practice project, identify responsible components, make only scoped changes, verify failures/results and retain a recovery path.

## 3. Beginner vocabulary

**Git** tracks source history; **commit** records snapshot; **branch** isolates work; **pull request** reviews changes; **CI** runs automatic checks; **CD** assists delivery; **secret** must not enter source history.

## 4. Guided practical from zero

1. In a disposable project with README and one sample index.html (or .md) write a minor safe change: update a practice page title. No real login credentials.
2. Inspect working folder and Git repository state. If authorized Git is installed, initialize project or use existing throwaway repo, and run:

~~~sh
git status
git add README.md
git diff --cached
git commit -m "docs: clarify beginner instructions"
git log -1 --oneline
~~~

3. Explain git add stages intended file changes; git diff --cached reviews exactly staged content; commit records them. If no changes or identity not set, the commit may fail and that must be logged.
4. Contrast tracked source with generated outputs. Add secrets and machine-specific config to ignore files before they are created, while knowing ignore rules do not erase secrets committed previously.
5. Define a simple CI check for Markdown presence/links or a tiny scripted unit test. Treat any workflow YAML as proposed until executed in an authorized repository.
6. Draw branch → review → tests → merge → deployment to staging → production approval. Never automatically deploy from unreviewed PRs or untrusted contributors using powerful credentials.
7. Plan release log with SHA, changed files, test result, operator, rollback target and linked issue. A green CI check cannot prove real user acceptance or data correctness by itself.
8. Demonstrate safe failure: automated build fails for broken link. The remedy is update file and rerun checks, not deleting the failing test.
9. Note that history rewriting to "hide" exposed credentials does not replace revocation/rotation. Secret exposure requires an incident response.
10. Compare manual release and controlled automated release, explaining trade-offs and ownership. Use least privilege and environment protections.

## 5. Guided variation

Only the README was meant to be staged, but git status shows a private .env file untracked. Explain how to ensure it stays out of commit and why past exposure still requires rotation.

## 6. Independent challenge

Write a small Git workflow for a practice tutorial repository, including one commit, two code/document checks, review, staging, release evidence and rollback plan. Use simulated status where tools are unavailable.

**Deliver:** Network/process diagram with text alternative, safe commands or procedural details, actual-or-simulated findings, rights/security check and reproducible acceptance-test register.

## 7. Model solution and verification

The staged diff must contain only intended public documents. CI is a gate for defined tests, not a blanket guarantee of security or operational readiness.

## 8. Faults and troubleshooting

Commit fails due identity → configure legitimate local author; secrets in history → revoke/rotate; CI success but broken UI → add manual smoke tests; branch conflict → review changes.

## 9. Five questions with answers

What is Git commit? Version snapshot. What is stage? Select intended changes. Does green CI imply production safe? No. Should .env with secrets be committed? No. What is rollback target? Known-good version.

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

**Next:** [NET-C](NET-C.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://docs.github.com/en/get-started/using-git/about-git

**Verification boundary:** Software provider changes and operating-system-specific behavior require supervised real tests before institutional release.
