# SAC05: How Shared Hosting and cPanel-Style Tenancy Works

**Knowledge collection:** Sacred · Cloud Platforms, from internals to mini implementation  
**Real-world inspiration:** shared hosting companies and control panels  
**Prerequisites:** [Sacred Quick Start](README.md) and basic files/terminal operations  
**Outcome:** Explain the request/data/control plane and operate one reproducible local analogy.  
**Required tools:** Python 3.10+ standard library and a text editor; no payment, GPU, provider account or Docker for default route.  
**Status:** Authored implementation tutorial; actual learner/platform-specific compatibility checks pending.

## 1. What is really happening?

A shared host sells accounts backed by a common underlying fleet. A control panel provisions file roots, databases, domain aliases, mailboxes, storage quotas and permissions. Proper OS/container isolation is vital because customers must not read each other's private files. The miniature only demonstrates directory mapping and quota metadata.

Think of a service provider as a business that operates more than an app screen: it combines a **control plane** (who may provision, change and delete), a **data plane** (serving real requests), persistent assets or compute, and operational commitments. Compare each of these against the limits of the local demonstration.

## 2. Architectural picture

~~~mermaid
flowchart LR
 A[Customer account]-->B[Provisioning layer]
 B-->C[Customer A document root]
 B-->D[Customer B document root]
 C-->E[Shared web server]
 D-->E
~~~

**Text alternative:** A Customer account  leads to B Provisioning layer  ; B leads to C Customer A document root  ; B leads to D Customer B document root  ; C leads to E Shared web server  ; D leads to E. This is a teaching sequence, not a topology of a real provider's proprietary systems.

## 3. Exact mini-platform setup (no paid services)

Open Command Prompt/PowerShell (Windows) or Terminal (Linux/macOS) in the **Tutorials repository root**. Substitute `py` for `python` where Windows uses the Python launcher; substitute `python3` on Linux/macOS. Run commands **one at a time**:

~~~sh
python Sacred/lab.py run SAC05
python Sacred/lab.py check SAC05
python Sacred/lab.py serve SAC05 --port 8765
~~~

Generated artifacts are under `Sacred/_work/SAC05/`; the important output is `tenants/alice/index.html and tenants/bob/index.html`. The `_work` directory is excluded from version control. Keep the demonstration on loopback, using synthetic data only.

**Local viewing URL:** http://127.0.0.1:8765/alice/. For HTTP examples, Ctrl+C stops the server. Start only one server on the same port at a time.

## 4. What to inspect, with an answer

Both fictional tenant sites exist; the simple local file server can show their folders but does **not enforce isolation**.

Each check uses the actual files created by `run`; `check` verifies local file hashes and this lab's specific invariant. It does not prove security, high availability or cloud-provider feature parity.

## 5. Guided investigation and changed-example task

1. Open `accounts.json`, explain each tenant's fictitious 5 MB quota, and contrast billing limit with actual filesystem quota enforcement.
2. Inspect both document roots, change Alice's sample page and verify Bob's file has not changed. Note that the default server is not a security boundary.
3. Visit `/alice/` and `/bob/` locally and note both sites served by same process. The toy doesn't map hostnames or authenticate customers.
4. Create a provisioning checklist: unique account ID, OS isolation, dedicated root, DNS, TLS, database permissions, resource limits, billing, backups, abuse handling and deletion lifecycle.
5. Write a cross-tenant access test that a **real** multi-tenant host must pass; mark NOT IMPLEMENTED in this demo rather than claiming it passes.

## 6. Build a version closer to the real thing

A realistic self-hosted shared platform could use separate containers or Linux users behind a managed proxy; add process isolation, filesystem ownership and independently tested quotas before any external access.

**Where the mini platform stops:** No tenant login, OS namespaces, file-access isolation, quota enforcement, domains, control panel, mail or billing.

## 7. Troubleshooting and recovery

Directory listing may expose training folders in the toy server. This is why it must stay on localhost and never host private customer data.

If you edit generated assets, the registered hashes may no longer match. That is a **useful failure**: document exactly what changed; rerun `run SAC05` only if overwriting the disposable practice artifacts is acceptable. Never delete real files or override access restrictions merely to make a tutorial pass.

## 8. Independent learner challenge

Draw the provider's workflow, name at least **five components** it needs in production, implement or modify one small local behavior, execute the check, and write a five-row test table with **expected, observed, PASS/FAIL/NOT RUN, environment and correction**. Explain how a real user or customer could be harmed if the missing production safeguard were ignored. Use no private personal data or public network exposure.

## 9. Quick check and model answer

**Question:** Why is two directory roots served by one Python process NOT equivalent to secure shared hosting?

**Model answer direction:** Explain the difference between the local analogy and a complete provider-operated service, specify the ownership of infrastructure and data, and include the operational/security limitation from Section 6. A diagram or a successfully generated file alone is not a deployment.

## 10. Assessment (30 points)

| Skill | Points |
| --- | ---: |
| Describe real components and control/data paths | 5 |
| Set up and examine the local artifact | 5 |
| Explain and test an independent variation | 5 |
| Diagnose a failure or missing safeguard | 5 |
| Compare local model with a real platform honestly | 5 |
| Security, privacy, offline access and evidence | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Actual software mastery requires a genuinely executed, observed result; do not award execution marks for an unrun paper plan.

## 11. Sources and next steps

**Official reference:** https://httpd.apache.org/docs/2.4/vhosts/  
**Lab commands:** [COMMANDS.md](COMMANDS.md)  
**Next lesson:** [SAC06](SAC06.md)  
**Scope:** A classroom-safe miniature, not a substitute for legal review, production engineering, provider infrastructure or independent penetration testing.
