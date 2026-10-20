# SAC25: Capstone: Assemble a Mini Cloud Platform from Hosting, Data and Inference

**Collection:** Sacred · Understand cloud platforms and build a small version  
**Platform comparison:** a combination of hosting, Vercel, Aiven, Hugging Face, observability and security patterns  
**Prerequisites:** [Sacred README](README.md) · [Exact command reference](COMMANDS.md)  
**Outcome:** Run a safe, small implementation, understand platform layers and document missing real-world safeguards.  
**Cost/access:** Default Python-standard-library route is local and free; optional cloud/Docker routes must be authorized and checked against current terms.  
**Time:** 3–6 hours (8–12 hours for the capstone)  
**Status:** Authored detailed guide. Provider account operations and independent learner testing are not asserted.

## 1. What the company actually provides

A cloud platform is a combination of independently operated control-plane and data-plane services, not a single web page. This capstone links the ideas studied: a static frontend, versioned deployment pointer, local database record, fixed-rule inference metadata, logging, checks and operator ownership. SAC25 creates an **integrated miniature artifact set**, not a managed cloud. It does not provide public authentication, production hosting or third-party billing.

**Every cloud service needs separate concerns:** provisioning and account management (**control plane**), serving user requests (**data plane**), durable assets or computations, security/identity, measurement, support, lifecycle management and reasonable cost controls. Your miniature covers only the mechanism named here.

## 2. System architecture

~~~mermaid
flowchart TD
 A[User opens local training site]-->B[Static hosting and release]
 B-->C[Application data SQLite]
 B-->D[Toy inference result]
 C-->E[Backup and checks]
 D-->F[Monitoring and logs]
 E-->G[Release approval]
 F-->G
~~~

**Text equivalent:** A User opens local training site  then B Static hosting and release  ; B then C Application data SQLite  ; B then D Toy inference result  ; C then E Backup and checks  ; D then F Monitoring and logs  ; E then G Release approval  ; F then G. It is a conceptual workflow, not a claim about any company's proprietary implementation.

## 3. Set up a mini version, exactly

From the **Tutorials repository root** run the following, one line at a time. On Windows replace `python` with `py` if that is your configured Python launcher; on Linux/macOS use `python3` if needed. Python 3.10+ is required.

~~~sh
python Sacred/lab.py run SAC25
python Sacred/lab.py check SAC25
python Sacred/lab.py serve SAC25 --port 8765
~~~

**Result location:** `Sacred/_work/SAC25/`. Inspect `site/index.html, app.db and deployment.json`. This directory is local generated work and ignored by Git. No real account, domain, password, payment or GPU is required.

**Local browser:** http://127.0.0.1:8765. Only one server can use port 8765 at once. Stop with Ctrl+C. The service binds to 127.0.0.1, not a public network address.


## 4. What successful verification means

Website, SQLite record and toy inference metadata exist. The local frontend can call two same-origin JSON APIs. The checker verifies the database and artifact integrity; HTTP responses still require observed manual browser/API checks.

`check` verifies the miniature's manifest hashes and a specific local invariant. It **does not** certify real platform access, application security, performance, production tenancy or external connectivity. Record actual version, output and PASS/FAIL/NOT RUN.

## 5. Guided practical, one operation at a time

1. List previous module responsibilities: SAC01 website, SAC06 deployment/rollback, SAC09 managed SQL, SAC13 model registry, SAC15 inference, SAC22 authorization, SAC24 monitoring.
2. Inspect generated `site/index.html`, `app.db` (lesson id=1, Find a file) and `deployment.json` (release practice-v1, toy prediction label and database backend SQLite).
3. Serve localhost HTML page and confirm browser content. Use the **Load lesson** and **Run toy predictor** buttons. These call local `/api/lessons` and `/api/predict` endpoints respectively and display JSON. This demonstrates frontend → local API → SQLite and a separate toy inference path, but does **not** add authorization or any real model.
4. Draw a true request flow: Browser → reverse proxy → frontend → authenticated API → database and inference → response → metrics. Identify which components are **not** implemented by the toy.
5. Write control-plane flow for onboarding a new customer: verify ownership/consent → allocate namespace → provision isolated storage/compute → set quotas → create billing record → configure monitoring → document deletion path.
6. Make an integration design that safely connects the SAC18 synthetic `/api/tasks` endpoint to a frontend on a separate loopback port via controlled requests. Explain CORS, separate origins and permissions; do not weaken browser security to make a toy work.
7. Create release procedure: source review → tests → immutable build → preview → owner approval → alias switch → smoke checks → rollback plan. Test SAC06 separately for version switching.
8. Write database migration and backup strategy. A code rollback cannot guarantee restore of a changed DB. Use synthetic data and an independently verified backup drill.
9. Create security table: auth/roles, cross-tenant isolation, secrets, TLS, rate limits, abuse reporting, logging redaction, backups, cost limits and dependency patching. Mark nearly all NOT IMPLEMENTED in the mini.
10. Define eight acceptance tests: website loads, DB record exists, toy inference result is explicit, files have known digest, no external network, public ports closed, simulated failure documented, release decision conservative.
11. Calculate a fictional monthly expense: compute ₦5,000 + database ₦3,000 + storage ₦1,000 + monitoring ₦1,000 = ₦10,000. This is arithmetic, not any provider's real fee.
12. Create final presentation comparing at least four real providers and your miniature, showing exactly which controls remain for legal/safe launch.

## 6. Common problems and how to recover

A browser page loading proves static HTTP only. Check each button separately, compare `/api/lessons` against the SQLite dummy record and verify `/api/predict` identifies the method as fixed rules. Never call this secure authentication or real hosted AI.

Treat generated `_work` as disposable. If a practice edit breaks the checksum, describe why before running `python Sacred/lab.py run SAC25` again. This reset may overwrite only the synthetic working artifacts, not a production application.

## 7. What the real platform has that this one lacks

No separate multi-service container orchestration, API authentication, vendor-scale reliability, managed control plane, DNS, TLS, distributed compute, automated rollouts, billing, incident response or audited isolation. Its same-process API is a learning integration only.

For a real public product, require isolation, credential management, auditable access control, monitoring, backups, policies, independent testing and an approved owner. Never expose this mini service through port forwarding or a public tunnel.

## 8. Independent assignment

Produce a complete mini-cloud design and controlled test pack for a fictional student learning platform: tenant onboarding, deploy, database, model registry, inference, storage, auth, monitoring, backup and billing; execute only a bounded localhost demonstration.

**Submission format:** A Markdown report with diagram and its text alternative, actual files/console evidence if created, at least six tests (expected, observed, PASS/FAIL/NOT RUN), one failure investigation and an explanation of what is still simulated. A hypothetical plan cannot earn hands-on execution marks.

## 9. Self-test with answer guidance

**Question:** Which missing capabilities prevent this local capstone from becoming a commercial alternative to Vercel, Aiven or Hugging Face?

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

**Documentation:** https://vercel.com/docs/build-output-api  
**Next:** [Sacred index](README.md)  
**Lab index:** [Sacred README](README.md)

**Current-platform note:** Service features, plans, pricing, APIs and documentation can change. Confirm official requirements before using actual cloud services or creating paid resources.
