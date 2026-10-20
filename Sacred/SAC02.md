# SAC02: How Domain Registrars, DNS Zones and Resolvers Work

**Knowledge collection:** Sacred · Cloud Platforms, from internals to mini implementation  
**Real-world inspiration:** domain registrars, authoritative DNS and recursive resolvers  
**Prerequisites:** [Sacred Quick Start](README.md) and basic files/terminal operations  
**Outcome:** Explain the request/data/control plane and operate one reproducible local analogy.  
**Required tools:** Python 3.10+ standard library and a text editor; no payment, GPU, provider account or Docker for default route.  
**Status:** Authored implementation tutorial; actual learner/platform-specific compatibility checks pending.

## 1. What is really happening?

A registrar records control over a domain; an authoritative DNS provider publishes records; a recursive resolver answers users and may cache. Registration, DNS hosting, and web hosting are different services. The reserved `.test` domain and loopback address are appropriate for this local illustration; our JSON resolver never registers a real domain.

Think of a service provider as a business that operates more than an app screen: it combines a **control plane** (who may provision, change and delete), a **data plane** (serving real requests), persistent assets or compute, and operational commitments. Compare each of these against the limits of the local demonstration.

## 2. Architectural picture

~~~mermaid
flowchart LR
 A[Browser name]-->B[Resolver]
 B-->C[Authoritative zone]
 C-->D[Address record]
 D-->E[Browser connects to host]
~~~

**Text alternative:** A Browser name  leads to B Resolver  ; B leads to C Authoritative zone  ; C leads to D Address record  ; D leads to E Browser connects to host . This is a teaching sequence, not a topology of a real provider's proprietary systems.

## 3. Exact mini-platform setup (no paid services)

Open Command Prompt/PowerShell (Windows) or Terminal (Linux/macOS) in the **Tutorials repository root**. Substitute `py` for `python` where Windows uses the Python launcher; substitute `python3` on Linux/macOS. Run commands **one at a time**:

~~~sh
python Sacred/lab.py run SAC02
python Sacred/lab.py check SAC02
python Sacred/lab.py lookup SAC02 www.practice.test
python Sacred/lab.py serve SAC02 --port 8765
~~~

Generated artifacts are under `Sacred/_work/SAC02/`; the important output is `zones.json`. The `_work` directory is excluded from version control. Keep the demonstration on loopback, using synthetic data only.

**Local viewing URL:** http://127.0.0.1:8765/lookup?name=www.practice.test. For HTTP examples, Ctrl+C stops the server. Start only one server on the same port at a time.

## 4. What to inspect, with an answer

Lookup for `www.practice.test` returns `127.0.0.1`; an unknown name returns NOT FOUND. No real DNS packet or public domain lookup is made.

Each check uses the actual files created by `run`; `check` verifies local file hashes and this lab's specific invariant. It does not prove security, high availability or cloud-provider feature parity.

## 5. Guided investigation and changed-example task

1. Inspect `zones.json`: each name maps to a practice address. Explain what real A and AAAA records represent and why CNAME aliases differ.
2. Use lookup on `api.practice.test`; then try `missing.practice.test` and record the negative response.
3. Open the loopback HTTP resolver endpoint. Distinguish an HTTP **simulation of DNS lookup** from actual UDP/TCP DNS protocol.
4. Change one record to documentation prefix `192.0.2.10`, rerun `check` to observe a hash mismatch, then reset with `run`; note that changing JSON does not alter OS DNS, TTL caches or registrar records.

## 6. Build a version closer to the real thing

On an authorized machine examine `nslookup example.com` or `dig example.com`, compare recursive answers and authoritative records. For a *true* local DNS service, use an isolated supported dnsmasq/CoreDNS installation; do not change system DNS globally without a rollback plan.

**Where the mini platform stops:** No registrar API, zone delegation, DNSSEC, TTL cache, UDP/TCP port 53, replication or real internet DNS visibility.

## 7. Troubleshooting and recovery

Some machines won't resolve `.test` through public DNS, and that's expected. Use the local `lookup` subcommand or local HTTP demonstration instead.

If you edit generated assets, the registered hashes may no longer match. That is a **useful failure**: document exactly what changed; rerun `run SAC02` only if overwriting the disposable practice artifacts is acceptable. Never delete real files or override access restrictions merely to make a tutorial pass.

## 8. Independent learner challenge

Draw the provider's workflow, name at least **five components** it needs in production, implement or modify one small local behavior, execute the check, and write a five-row test table with **expected, observed, PASS/FAIL/NOT RUN, environment and correction**. Explain how a real user or customer could be harmed if the missing production safeguard were ignored. Use no private personal data or public network exposure.

## 9. Quick check and model answer

**Question:** If a domain is renewed but the website is down, which independent components could have failed?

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

**Official reference:** https://www.cloudflare.com/learning/dns/what-is-dns/  
**Lab commands:** [COMMANDS.md](COMMANDS.md)  
**Next lesson:** [SAC03](SAC03.md)  
**Scope:** A classroom-safe miniature, not a substitute for legal review, production engineering, provider infrastructure or independent penetration testing.
