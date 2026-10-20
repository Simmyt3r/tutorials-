# SAC06: How Vercel Builds, Previews, Deploys and Rolls Back

**Knowledge collection:** Sacred · Cloud Platforms, from internals to mini implementation  
**Real-world inspiration:** Vercel, Netlify and other Git-connected PaaS deployment services  
**Prerequisites:** [Sacred Quick Start](README.md) and basic files/terminal operations  
**Outcome:** Explain the request/data/control plane and operate one reproducible local analogy.  
**Required tools:** Python 3.10+ standard library and a text editor; no payment, GPU, provider account or Docker for default route.  
**Status:** Authored implementation tutorial; actual learner/platform-specific compatibility checks pending.

## 1. What is really happening?

Vercel connects source changes to builds and immutable deploy artifacts, provides preview deployments and routes a domain/alias to an accepted release. Modern Vercel has static assets, functions, routing, caching and advanced operational capabilities; a local two-folder switch only demonstrates **release immutability and alias promotion**, not Vercel itself. <Cite> is not copied here: review official docs in References.

Think of a service provider as a business that operates more than an app screen: it combines a **control plane** (who may provision, change and delete), a **data plane** (serving real requests), persistent assets or compute, and operational commitments. Compare each of these against the limits of the local demonstration.

## 2. Architectural picture

~~~mermaid
flowchart LR
 A[Git commit]-->B[Build runner]
 B-->C[Immutable release artifact]
 C-->D[Preview URL]
 D-->E[Promote to production alias]
 E-->F[Monitor and roll back]
~~~

**Text alternative:** A Git commit  leads to B Build runner  ; B leads to C Immutable release artifact  ; C leads to D Preview URL  ; D leads to E Promote to production alias  ; E leads to F Monitor and roll back . This is a teaching sequence, not a topology of a real provider's proprietary systems.

## 3. Exact mini-platform setup (no paid services)

Open Command Prompt/PowerShell (Windows) or Terminal (Linux/macOS) in the **Tutorials repository root**. Substitute `py` for `python` where Windows uses the Python launcher; substitute `python3` on Linux/macOS. Run commands **one at a time**:

~~~sh
python Sacred/lab.py run SAC06
python Sacred/lab.py check SAC06
python Sacred/lab.py serve SAC06 --port 8765
~~~

Generated artifacts are under `Sacred/_work/SAC06/`; the important output is `releases/v1/index.html, releases/v2/index.html, active.json`. The `_work` directory is excluded from version control. Keep the demonstration on loopback, using synthetic data only.

**Local viewing URL:** http://127.0.0.1:8765. For HTTP examples, Ctrl+C stops the server. Start only one server on the same port at a time.

## 4. What to inspect, with an answer

Local server displays v2 initially. After rollback, a newly started server displays v1. The `check` command verifies the pointer targets an existing release.

Each check uses the actual files created by `run`; `check` verifies local file hashes and this lab's specific invariant. It does not prove security, high availability or cloud-provider feature parity.

## 5. Guided investigation and changed-example task

1. Inspect two immutable release directories and `active.json`. Record that both files exist without mutating their contents.
2. Start the server and view v2. Stop the server with Ctrl+C; run `python Sacred/lab.py rollback SAC06 v1`, then `check SAC06`, restart server and view v1.
3. Explain why the simple demo restarts to pick up active release while a real router can switch aliases dynamically. Never call this a real global CDN deployment.
4. Create a preview → QA → promote → monitor → rollback release checklist, including build logs, environment configuration and data-migration compatibility.
5. Experiment with reversing to v2. Document why an application rollback may not reverse database migrations or corrupted customer data.

## 6. Build a version closer to the real thing

For real Vercel projects use official Git integration or Vercel CLI on a separately approved deployment project. Evaluate build output, unique preview URLs, domain aliases, immutable artifacts, serverless runtime limits and team permissions. Do not push to production as part of this exercise.

**Where the mini platform stops:** No Git hooks, remote build workers, actual preview hostname, edge network, function scaling, access controls or project team billing.

## 7. Troubleshooting and recovery

Rollback while the existing demo server is running may not change its directory until restarted; stop and restart. Invalid release IDs are intentionally rejected.

If you edit generated assets, the registered hashes may no longer match. That is a **useful failure**: document exactly what changed; rerun `run SAC06` only if overwriting the disposable practice artifacts is acceptable. Never delete real files or override access restrictions merely to make a tutorial pass.

## 8. Independent learner challenge

Draw the provider's workflow, name at least **five components** it needs in production, implement or modify one small local behavior, execute the check, and write a five-row test table with **expected, observed, PASS/FAIL/NOT RUN, environment and correction**. Explain how a real user or customer could be harmed if the missing production safeguard were ignored. Use no private personal data or public network exposure.

## 9. Quick check and model answer

**Question:** What is the difference between generating a build artifact and promoting an already-built release to the production URL?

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

**Official reference:** https://vercel.com/docs/deployments  
**Lab commands:** [COMMANDS.md](COMMANDS.md)  
**Next lesson:** [SAC07](SAC07.md)  
**Scope:** A classroom-safe miniature, not a substitute for legal review, production engineering, provider infrastructure or independent penetration testing.
