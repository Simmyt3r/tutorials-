# SAC18: How Supabase Connects Database, Auth, Storage and APIs

**Collection:** Sacred · Understand cloud platforms and build a small version  
**Platform comparison:** Supabase Postgres, REST APIs, Auth, Realtime and Storage  
**Prerequisites:** [Sacred README](README.md) · [Exact command reference](COMMANDS.md)  
**Outcome:** Run a safe, small implementation, understand platform layers and document missing real-world safeguards.  
**Cost/access:** Default Python-standard-library route is local and free; optional cloud/Docker routes must be authorized and checked against current terms.  
**Time:** 3–6 hours (8–12 hours for the capstone)  
**Status:** Authored detailed guide. Provider account operations and independent learner testing are not asserted.

## 1. What the company actually provides

Supabase packages a managed Postgres backend with API access, authentication, storage, realtime and developer tooling. SQL privileges and Row-Level Security are essential; a client-side key alone cannot replace authorization policy. The miniature implements **read-only, unauthenticated synthetic task JSON** backed by SQLite, not the real Supabase stack. Never expose real information through this example.

**Every cloud service needs separate concerns:** provisioning and account management (**control plane**), serving user requests (**data plane**), durable assets or computations, security/identity, measurement, support, lifecycle management and reasonable cost controls. Your miniature covers only the mechanism named here.

## 2. System architecture

~~~mermaid
flowchart LR
 A[App request]-->B[API gateway/auth]
 B-->C[Postgres with RLS]
 B-->D[Storage]
 C-->E[Change event/realtime]
 E-->F[App subscriber]
~~~

**Text equivalent:** A App request  then B API gateway/auth  ; B then C Postgres with RLS  ; B then D Storage  ; C then E Change event/realtime  ; E then F App subscriber . It is a conceptual workflow, not a claim about any company's proprietary implementation.

## 3. Set up a mini version, exactly

From the **Tutorials repository root** run the following, one line at a time. On Windows replace `python` with `py` if that is your configured Python launcher; on Linux/macOS use `python3` if needed. Python 3.10+ is required.

~~~sh
python Sacred/lab.py run SAC18
python Sacred/lab.py check SAC18
python Sacred/lab.py serve SAC18 --port 8765
~~~

**Result location:** `Sacred/_work/SAC18/`. Inspect `backend.db and backend.json`. This directory is local generated work and ignored by Git. No real account, domain, password, payment or GPU is required.

**Local browser:** http://127.0.0.1:8765/api/tasks. Only one server can use port 8765 at once. Stop with Ctrl+C. The service binds to 127.0.0.1, not a public network address.


## 4. What successful verification means

The app returns one dummy task; the SQLite table has one row. This is **not** proof of Supabase Auth, Postgres, RLS or Storage.

`check` verifies the miniature's manifest hashes and a specific local invariant. It **does not** certify real platform access, application security, performance, production tenancy or external connectivity. Record actual version, output and PASS/FAIL/NOT RUN.

## 5. Guided practical, one operation at a time

1. Inspect `backend.json`, especially `rls_implemented: false` and loopback-only access statement. No user account or RLS policy exists in this toy.
2. Open `backend.db`, inspect one task with id=1 and title Complete a sample lesson.
3. Start local mini service and visit `/api/tasks`. Explain browser → API handler → SQL query → JSON response and how GET differs from write operations.
4. Draw the missing real authentication flow: user identity → signed session → data API authorization → database roles and RLS → row filtering.
5. Write a conceptual SQL RLS policy that would restrict a `tasks.user_id` row to an authenticated owner's `auth.uid()` in real Supabase. Do not enable a public anonymous blanket read of private rows.
6. Explain that tables exposed to Supabase's Data API also need appropriate schema access grants, plus RLS where the exposure model requires; security configuration differs by project.
7. For a closer **real local stack**, on a compatible Docker-enabled computer and disposable folder run official CLI workflow `npm install supabase --save-dev`, `npx supabase init`, `npx supabase start`; check published CLI/runtime requirements and local network binding. Use **only** local synthetic records and `npx supabase stop` afterward.
8. Never expose the default local Supabase stack publicly: it's development infrastructure, not configured with production TLS, access or rate limits.
9. Build eight-case test matrix for public vs private task reads, owner/nonowner writes, expired identity, storage access, malformed input, migration and cleanup. Mark identity tests NOT IMPLEMENTED in SAC18.

## 6. Common problems and how to recover

If a real Supabase local start fails, check Docker engine and CLI version; do not bypass security or fall back to public hosted data. If tasks are visible anonymously in the toy, that is intentional and why it must remain loopback.

Treat generated `_work` as disposable. If a practice edit breaks the checksum, describe why before running `python Sacred/lab.py run SAC18` again. This reset may overwrite only the synthetic working artifacts, not a production application.

## 7. What the real platform has that this one lacks

No PostgreSQL, RLS, JWT validation, secure sessions, multi-tenant authorization, uploads, realtime replication, migrations or true Supabase API contract.

For a real public product, require isolation, credential management, auditable access control, monitoring, backups, policies, independent testing and an approved owner. Never expose this mini service through port forwarding or a public tunnel.

## 8. Independent assignment

Design a three-role backend (student, reviewer, admin) for synthetic lessons with row permission matrix, three authenticated API cases and a migration/restore plan.

**Submission format:** A Markdown report with diagram and its text alternative, actual files/console evidence if created, at least six tests (expected, observed, PASS/FAIL/NOT RUN), one failure investigation and an explanation of what is still simulated. A hypothetical plan cannot earn hands-on execution marks.

## 9. Self-test with answer guidance

**Question:** Why must an API endpoint enforce per-user row access even if its UI hides private records?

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

**Documentation:** https://supabase.com/docs/guides/local-development  
**Next:** [SAC19](SAC19.md)  
**Lab index:** [Sacred README](README.md)

**Current-platform note:** Service features, plans, pricing, APIs and documentation can change. Confirm official requirements before using actual cloud services or creating paid resources.
