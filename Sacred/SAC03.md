# SAC03: How Reverse Proxies and Routing Gateways Work

**Knowledge collection:** Sacred · Cloud Platforms, from internals to mini implementation  
**Real-world inspiration:** Nginx, Apache reverse proxy, ingress controllers  
**Prerequisites:** [Sacred Quick Start](README.md) and basic files/terminal operations  
**Outcome:** Explain the request/data/control plane and operate one reproducible local analogy.  
**Required tools:** Python 3.10+ standard library and a text editor; no payment, GPU, provider account or Docker for default route.  
**Status:** Authored implementation tutorial; actual learner/platform-specific compatibility checks pending.

## 1. What is really happening?

A reverse proxy receives user requests, chooses a backend by hostname/path and may terminate TLS, control access, cache or log. The front door is distinct from the application behind it. Our toy returns the resolved practice route; it does **not forward network traffic** to another process.

Think of a service provider as a business that operates more than an app screen: it combines a **control plane** (who may provision, change and delete), a **data plane** (serving real requests), persistent assets or compute, and operational commitments. Compare each of these against the limits of the local demonstration.

## 2. Architectural picture

~~~mermaid
flowchart LR
 A[Browser URL path]-->B[Gateway router]
 B-->|/app|C[Application handler]
 B-->|/api|D[API handler]
 B-->|/|E[Public website]
~~~

**Text alternative:** A Browser URL path  leads to B Gateway router  ; B leads to |/app|C Application handler  ; B leads to |/api|D API handler  ; B leads to |/|E Public website . This is a teaching sequence, not a topology of a real provider's proprietary systems.

## 3. Exact mini-platform setup (no paid services)

Open Command Prompt/PowerShell (Windows) or Terminal (Linux/macOS) in the **Tutorials repository root**. Substitute `py` for `python` where Windows uses the Python launcher; substitute `python3` on Linux/macOS. Run commands **one at a time**:

~~~sh
python Sacred/lab.py run SAC03
python Sacred/lab.py check SAC03
python Sacred/lab.py serve SAC03 --port 8765
~~~

Generated artifacts are under `Sacred/_work/SAC03/`; the important output is `routes.json`. The `_work` directory is excluded from version control. Keep the demonstration on loopback, using synthetic data only.

**Local viewing URL:** http://127.0.0.1:8765/app. For HTTP examples, Ctrl+C stops the server. Start only one server on the same port at a time.

## 4. What to inspect, with an answer

GET `/app` responds with `route: practice application`; the JSON route table maps three URL prefixes.

Each check uses the actual files created by `run`; `check` verifies local file hashes and this lab's specific invariant. It does not prove security, high availability or cloud-provider feature parity.

## 5. Guided investigation and changed-example task

1. Open `routes.json` and draw prefix matching for `/`, `/app`, `/api`. Describe why most-specific matches should precede the default catch-all.
2. Visit `/app` and `/health`; read returned JSON. `/api` is listed in the metadata but **not actually proxied** by the demo, a deliberate boundary.
3. Plan a second backend `127.0.0.1:9001` on paper and map `/api` to it; list timeout, no-backend, failed health check and retry decisions.
4. Create a request-routing test matrix with paths `/app`, `/health`, `/unknown` and expected results. Do not claim full proxy behavior from a static route table.

## 6. Build a version closer to the real thing

For a real reverse proxy use supported Caddy/Nginx with two loopback-only backend services. Inspect upstream health, forwarded headers, body size and TLS separately; never expose an admin interface.

**Where the mini platform stops:** This mini gateway resolves one prefix but does not proxy TCP/HTTP streams, balance load or terminate TLS.

## 7. Troubleshooting and recovery

A wildcard default route can hide unknown paths. Describe 404 versus legitimate catch-all design, and why proxy headers must not be trusted blindly.

If you edit generated assets, the registered hashes may no longer match. That is a **useful failure**: document exactly what changed; rerun `run SAC03` only if overwriting the disposable practice artifacts is acceptable. Never delete real files or override access restrictions merely to make a tutorial pass.

## 8. Independent learner challenge

Draw the provider's workflow, name at least **five components** it needs in production, implement or modify one small local behavior, execute the check, and write a five-row test table with **expected, observed, PASS/FAIL/NOT RUN, environment and correction**. Explain how a real user or customer could be harmed if the missing production safeguard were ignored. Use no private personal data or public network exposure.

## 9. Quick check and model answer

**Question:** Why can one public domain serve a website and an API from two independent processes?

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

**Official reference:** https://docs.nginx.com/nginx/admin-guide/web-server/reverse-proxy/  
**Lab commands:** [COMMANDS.md](COMMANDS.md)  
**Next lesson:** [SAC04](SAC04.md)  
**Scope:** A classroom-safe miniature, not a substitute for legal review, production engineering, provider infrastructure or independent penetration testing.
