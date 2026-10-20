# SAC01: How Hosting Companies Serve Websites

**Knowledge collection:** Sacred · Cloud Platforms, from internals to mini implementation  
**Real-world inspiration:** shared hosting, static hosts and VPS web servers  
**Prerequisites:** [Sacred Quick Start](README.md) and basic files/terminal operations  
**Outcome:** Explain the request/data/control plane and operate one reproducible local analogy.  
**Required tools:** Python 3.10+ standard library and a text editor; no payment, GPU, provider account or Docker for default route.  
**Status:** Authored implementation tutorial; actual learner/platform-specific compatibility checks pending.

## 1. What is really happening?

A hosting service accepts a deployment, stores files or runs an application, chooses an address, serves incoming requests and supplies billing/support/security around it. The developer uploads site content; the provider operates servers, routing and uptime. DNS and hosting are distinct. Static content is files; dynamic content executes code.

Think of a service provider as a business that operates more than an app screen: it combines a **control plane** (who may provision, change and delete), a **data plane** (serving real requests), persistent assets or compute, and operational commitments. Compare each of these against the limits of the local demonstration.

## 2. Architectural picture

~~~mermaid
flowchart LR
 A[Website files]-->B[Host filesystem]
 B-->C[HTTP server]
 C-->D[Browser requests]
 D-->E[HTML response]
~~~

**Text alternative:** A Website files  leads to B Host filesystem  ; B leads to C HTTP server  ; C leads to D Browser requests  ; D leads to E HTML response . This is a teaching sequence, not a topology of a real provider's proprietary systems.

## 3. Exact mini-platform setup (no paid services)

Open Command Prompt/PowerShell (Windows) or Terminal (Linux/macOS) in the **Tutorials repository root**. Substitute `py` for `python` where Windows uses the Python launcher; substitute `python3` on Linux/macOS. Run commands **one at a time**:

~~~sh
python Sacred/lab.py run SAC01
python Sacred/lab.py check SAC01
python Sacred/lab.py serve SAC01 --port 8765
~~~

Generated artifacts are under `Sacred/_work/SAC01/`; the important output is `site/index.html`. The `_work` directory is excluded from version control. Keep the demonstration on loopback, using synthetic data only.

**Local viewing URL:** http://127.0.0.1:8765. For HTTP examples, Ctrl+C stops the server. Start only one server on the same port at a time.

## 4. What to inspect, with an answer

The HTML includes Practice static host and the HTTP response comes from your computer, not the internet.

Each check uses the actual files created by `run`; `check` verifies local file hashes and this lab's specific invariant. It does not prove security, high availability or cloud-provider feature parity.

## 5. Guided investigation and changed-example task

1. Open the generated `Sacred/_work/SAC01/site/index.html` in a text editor and change only its heading to a fictional school name.
2. Run `check SAC01` before and after the edit. The latter should report a hash mismatch because the verified artifact changed; rerun `run SAC01` to restore the baseline, or explain how a reviewed deployment manifest should be regenerated.
3. Open the served URL and inspect the HTTP status and page body using browser Developer Tools. Stop the server with Ctrl+C.
4. Explain which component would need to change to host a Python-backed app or a real student login; never put private records in a public site folder.

## 6. Build a version closer to the real thing

For a realistic next step, replace the Python development host with a supported local Nginx or Apache container and compare document root, logs, read-only file permissions and reverse proxy requirements. Do not open a public port.

**Where the mini platform stops:** No multi-tenant isolation, HTTPS, hosting control plane, customer onboarding, uptime SLA, billing or managed backups.

## 7. Troubleshooting and recovery

Wrong current working directory or port already in use. Check that you are running from repository root; use 8766 if 8765 is occupied; do not use administrator privilege merely to bind a demo.

If you edit generated assets, the registered hashes may no longer match. That is a **useful failure**: document exactly what changed; rerun `run SAC01` only if overwriting the disposable practice artifacts is acceptable. Never delete real files or override access restrictions merely to make a tutorial pass.

## 8. Independent learner challenge

Draw the provider's workflow, name at least **five components** it needs in production, implement or modify one small local behavior, execute the check, and write a five-row test table with **expected, observed, PASS/FAIL/NOT RUN, environment and correction**. Explain how a real user or customer could be harmed if the missing production safeguard were ignored. Use no private personal data or public network exposure.

## 9. Quick check and model answer

**Question:** Which part of a hosting company is a customer paying for beyond file storage? Describe routing, operations, uptime monitoring, support and security.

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

**Official reference:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works  
**Lab commands:** [COMMANDS.md](COMMANDS.md)  
**Next lesson:** [SAC02](SAC02.md)  
**Scope:** A classroom-safe miniature, not a substitute for legal review, production engineering, provider infrastructure or independent penetration testing.
