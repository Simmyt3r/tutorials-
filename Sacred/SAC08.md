# SAC08: How CDNs Cache Assets Near Their Users

**Knowledge collection:** Sacred · Cloud Platforms, from internals to mini implementation  
**Real-world inspiration:** Cloudflare, Fastly, Vercel CDN and caching reverse proxies  
**Prerequisites:** [Sacred Quick Start](README.md) and basic files/terminal operations  
**Outcome:** Explain the request/data/control plane and operate one reproducible local analogy.  
**Required tools:** Python 3.10+ standard library and a text editor; no payment, GPU, provider account or Docker for default route.  
**Status:** Authored implementation tutorial; actual learner/platform-specific compatibility checks pending.

## 1. What is really happening?

A content delivery network distributes static assets over geographically dispersed edge nodes, reducing origin requests and latency. Cache-control, cache keys, TTL, purging, personalization and origin safety matter. This mini records **cache intent and an asset checksum**, and serves a copy; its X-Sacred-Cache header is not evidence of a true edge hit/miss or geographic distribution.

Think of a service provider as a business that operates more than an app screen: it combines a **control plane** (who may provision, change and delete), a **data plane** (serving real requests), persistent assets or compute, and operational commitments. Compare each of these against the limits of the local demonstration.

## 2. Architectural picture

~~~mermaid
flowchart LR
 A[Visitor]-->B[Edge cache]
 B-->|hit|C[Cached asset]
 B-->|miss|D[Origin server]
 D-->E[Store with TTL]
 E-->C
~~~

**Text alternative:** A Visitor  leads to B Edge cache  ; B leads to |hit|C Cached asset  ; B leads to |miss|D Origin server  ; D leads to E Store with TTL  ; E leads to C. This is a teaching sequence, not a topology of a real provider's proprietary systems.

## 3. Exact mini-platform setup (no paid services)

Open Command Prompt/PowerShell (Windows) or Terminal (Linux/macOS) in the **Tutorials repository root**. Substitute `py` for `python` where Windows uses the Python launcher; substitute `python3` on Linux/macOS. Run commands **one at a time**:

~~~sh
python Sacred/lab.py run SAC08
python Sacred/lab.py check SAC08
python Sacred/lab.py serve SAC08 --port 8765
~~~

Generated artifacts are under `Sacred/_work/SAC08/`; the important output is `origin.txt and cache.json`. The `_work` directory is excluded from version control. Keep the demonstration on loopback, using synthetic data only.

**Local viewing URL:** http://127.0.0.1:8765/asset. For HTTP examples, Ctrl+C stops the server. Start only one server on the same port at a time.

## 4. What to inspect, with an answer

`cache.json` contains SHA256 of synthetic origin and a 60-second teaching TTL. Local `/asset` returns the public practice text.

Each check uses the actual files created by `run`; `check` verifies local file hashes and this lab's specific invariant. It does not prove security, high availability or cloud-provider feature parity.

## 5. Guided investigation and changed-example task

1. Open `origin.txt` and the metadata; verify the stored sha256 matches file bytes using `check`.
2. Request `/asset` twice in one local session; note identical public content and toy cache header. Do **not** infer a real cache HIT from the header.
3. Explain hit, miss, stale response, TTL and invalidation with a fictional diagram of Lagos and Abuja clients. No actual location measurements are made.
4. Change `origin.txt` on a disposable copy and observe `check` mismatch against the registered checksum; propose a purge/versioned-asset design.
5. Design a cache key based on URL and selected safe request parameters. Explain why private authenticated content must not be cached publicly without correct authorization/Vary rules.

## 6. Build a version closer to the real thing

To move closer to a real CDN, configure Nginx proxy_cache or Varnish on loopback with a separate origin, record cache HIT/MISS counters, and then compare measured response times. A single machine still isn't a global CDN.

**Where the mini platform stops:** No actual shared HTTP cache, cache eviction, TTL enforcement, regional edges, invalidation API, WAF or DDoS protection.

## 7. Troubleshooting and recovery

Do not confuse browser cache, service-worker cache, reverse-proxy cache and a multi-region CDN. Each has separate invalidation and trust boundaries.

If you edit generated assets, the registered hashes may no longer match. That is a **useful failure**: document exactly what changed; rerun `run SAC08` only if overwriting the disposable practice artifacts is acceptable. Never delete real files or override access restrictions merely to make a tutorial pass.

## 8. Independent learner challenge

Draw the provider's workflow, name at least **five components** it needs in production, implement or modify one small local behavior, execute the check, and write a five-row test table with **expected, observed, PASS/FAIL/NOT RUN, environment and correction**. Explain how a real user or customer could be harmed if the missing production safeguard were ignored. Use no private personal data or public network exposure.

## 9. Quick check and model answer

**Question:** Why might caching a personalized dashboard publicly be a severe data privacy failure?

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

**Official reference:** https://developers.cloudflare.com/cache/  
**Lab commands:** [COMMANDS.md](COMMANDS.md)  
**Next lesson:** [SAC09: Managed databases](SAC09.md)  
**Scope:** A classroom-safe miniature, not a substitute for legal review, production engineering, provider infrastructure or independent penetration testing.
