# SAC19: How Neon Branches and Isolates PostgreSQL Environments

**Collection:** Sacred · Understand cloud platforms and build a small version  
**Platform comparison:** Neon serverless Postgres branching and dev/test databases  
**Prerequisites:** [Sacred README](README.md) · [Exact command reference](COMMANDS.md)  
**Outcome:** Run a safe, small implementation, understand platform layers and document missing real-world safeguards.  
**Cost/access:** Default Python-standard-library route is local and free; optional cloud/Docker routes must be authorized and checked against current terms.  
**Time:** 3–6 hours (8–12 hours for the capstone)  
**Status:** Authored detailed guide. Provider account operations and independent learner testing are not asserted.

## 1. What the company actually provides

Database branching creates an isolated state derived from a known base, so preview work can run migrations and tests without changing production data. Neon implements branching with its own managed architecture, storage and compute controls; the demo uses **two independent SQLite files** to illustrate isolation only. Copying a live SQLite file without a safe backup transaction is not a general safe branching method.

**Every cloud service needs separate concerns:** provisioning and account management (**control plane**), serving user requests (**data plane**), durable assets or computations, security/identity, measurement, support, lifecycle management and reasonable cost controls. Your miniature covers only the mechanism named here.

## 2. System architecture

~~~mermaid
flowchart LR
 A[Main database state]-->B[Branch snapshot]
 B-->C[Preview independent changes]
 C-->D[Run migrations/tests]
 D-->E{Approved?}
 E-->|Yes|F[Apply reviewed migration to main]
 E-->|No|G[Discard branch]
~~~

**Text equivalent:** A Main database state  then B Branch snapshot  ; B then C Preview independent changes  ; C then D Run migrations/tests  ; D then E{Approved?} ; E then |Yes|F Apply reviewed migration to main  ; E then |No|G Discard branch . It is a conceptual workflow, not a claim about any company's proprietary implementation.

## 3. Set up a mini version, exactly

From the **Tutorials repository root** run the following, one line at a time. On Windows replace `python` with `py` if that is your configured Python launcher; on Linux/macOS use `python3` if needed. Python 3.10+ is required.

~~~sh
python Sacred/lab.py run SAC19
python Sacred/lab.py check SAC19
~~~

**Result location:** `Sacred/_work/SAC19/`. Inspect `main.db and preview.db`. This directory is local generated work and ignored by Git. No real account, domain, password, payment or GPU is required.


## 4. What successful verification means

Main count=1 and preview count=2 in distinct SQLite files, verified by the checker.

`check` verifies the miniature's manifest hashes and a specific local invariant. It **does not** certify real platform access, application security, performance, production tenancy or external connectivity. Record actual version, output and PASS/FAIL/NOT RUN.

## 5. Guided practical, one operation at a time

1. Inspect `main.db` and `preview.db` using SQLite. Main has one row `before branching`, preview has that row and a second `preview only`.
2. Explain snapshot → independently modified preview → test → decide → apply reviewed migration separately to main. An experimental branch should not automatically alter production.
3. Write a Python sqlite3 query for both file row counts and compare 1 versus 2; the local checker performs this exact invariant.
4. Change the preview-only dummy row and verify main stays unchanged; this proves this **toy file separation**, not true copy-on-write database storage.
5. Explain risk of copying a database while it has active writes: use supported consistent backups/snapshots when real data are involved.
6. Design preview environment with temporary connection string, read-only seed credentials, authorized roles and time-to-live cleanup. Never clone real customer records into unprotected previews.
7. Define migration replay: develop/test migration script in branch; if approved, apply through a separate production change process with backup and rollback considerations.
8. Compare branch and replica: a replica follows source changes, a branch allows divergent edits. They are not interchangeable consistency guarantees.
9. List costs and controls for real DBaaS: compute while queries run, storage, data transfer, backups, PITR and expiration of ephemeral branches.

## 6. Common problems and how to recover

If main unexpectedly has preview row, you ran the query against the wrong file or modified it manually; stop and inspect paths before any reset. Never apply this lesson to live business data.

Treat generated `_work` as disposable. If a practice edit breaks the checksum, describe why before running `python Sacred/lab.py run SAC19` again. This reset may overwrite only the synthetic working artifacts, not a production application.

## 7. What the real platform has that this one lacks

No Neon API, Postgres protocol, copy-on-write storage, separated compute, autoscaling, PITR, multi-branch metadata, tenancy or connection pooling.

For a real public product, require isolation, credential management, auditable access control, monitoring, backups, policies, independent testing and an approved owner. Never expose this mini service through port forwarding or a public tunnel.

## 8. Independent assignment

Prepare migration plan for fictional study-tracker database with main/preview branch, rollback criteria, privacy controls and a test matrix demonstrating isolation.

**Submission format:** A Markdown report with diagram and its text alternative, actual files/console evidence if created, at least six tests (expected, observed, PASS/FAIL/NOT RUN), one failure investigation and an explanation of what is still simulated. A hypothetical plan cannot earn hands-on execution marks.

## 9. Self-test with answer guidance

**Question:** Why does using a production database URL in a preview branch defeat the point of having an isolated preview?

**Model answer direction:** Identify the security, scale, persistence and operational boundaries. Distinguish storing bytes or displaying JSON from a production service with customers, promises and consequences.

## 10. Assessment rubric

| Criterion | Marks |
| --- | ---: |
| Explain real platform architecture | 5 |
| Follow correct mini implementation | 5 |
| Independently change/test synthetic example | 5 |
| Inspect and report actual verification evidence | 5 |
| Identify production gaps and failures | 5 |
| Privacy, ethics, operations and documentation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. No production capability or hosted vendor equivalence is certified.

## 11. Official reference and continuation

**Documentation:** https://neon.com/docs/introduction/branching  
**Next:** [SAC20](SAC20.md)  
**Lab index:** [Sacred README](README.md)

**Current-platform note:** Service features, plans, pricing, APIs and documentation can change. Confirm official requirements before using actual cloud services or creating paid resources.
