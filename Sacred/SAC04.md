# SAC04: How HTTPS, Certificates and Certificate Authorities Work

**Knowledge collection:** Sacred · Cloud Platforms, from internals to mini implementation  
**Real-world inspiration:** certificate authorities, Let's Encrypt, TLS terminators  
**Prerequisites:** [Sacred Quick Start](README.md) and basic files/terminal operations  
**Outcome:** Explain the request/data/control plane and operate one reproducible local analogy.  
**Required tools:** Python 3.10+ standard library and a text editor; no payment, GPU, provider account or Docker for default route.  
**Status:** Authored implementation tutorial; actual learner/platform-specific compatibility checks pending.

## 1. What is really happening?

TLS lets a browser authenticate a server identity through certificate trust and encrypt traffic in transit. Domain control validation, expiry, SAN hostnames, private-key secrecy and renewal are essential. A certificate-policy JSON file does not establish HTTPS. SAC04 deliberately models inventory; an optional real self-signed local experiment is separate and will remain untrusted by browsers.

Think of a service provider as a business that operates more than an app screen: it combines a **control plane** (who may provision, change and delete), a **data plane** (serving real requests), persistent assets or compute, and operational commitments. Compare each of these against the limits of the local demonstration.

## 2. Architectural picture

~~~mermaid
flowchart LR
 A[Browser HTTPS request]-->B[Server certificate]
 B-->C[Trust chain and hostname]
 C-->D[TLS handshake]
 D-->E[Encrypted HTTP]
~~~

**Text alternative:** A Browser HTTPS request  leads to B Server certificate  ; B leads to C Trust chain and hostname  ; C leads to D TLS handshake  ; D leads to E Encrypted HTTP . This is a teaching sequence, not a topology of a real provider's proprietary systems.

## 3. Exact mini-platform setup (no paid services)

Open Command Prompt/PowerShell (Windows) or Terminal (Linux/macOS) in the **Tutorials repository root**. Substitute `py` for `python` where Windows uses the Python launcher; substitute `python3` on Linux/macOS. Run commands **one at a time**:

~~~sh
python Sacred/lab.py run SAC04
python Sacred/lab.py check SAC04
~~~

Generated artifacts are under `Sacred/_work/SAC04/`; the important output is `certificate_policy.json`. The `_work` directory is excluded from version control. Keep the demonstration on loopback, using synthetic data only.

## 4. What to inspect, with an answer

The file explicitly declares `real_certificate_generated: false`. The main `serve` command stays **HTTP**, not HTTPS.

Each check uses the actual files created by `run`; `check` verifies local file hashes and this lab's specific invariant. It does not prove security, high availability or cloud-provider feature parity.

## 5. Guided investigation and changed-example task

1. Inspect certificate policy and note hostname, development-only trust and explicit false generation status.
2. Write a table explaining private key, certificate, CA root, SAN, expiration and renewal. A leaked private key invalidates trust even if certificate has not expired.
3. Optional advanced local-only real handshake: if OpenSSL is installed and allowed, create one-day self-signed key and certificate **inside a disposable folder** with `openssl req -x509 -nodes -newkey rsa:2048 -keyout key.pem -out cert.pem -days 1 -subj "/CN=localhost"`. Do not commit the private key.
4. A Python HTTPS server requires wrapping `HTTPServer.socket` with `ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)` loaded from the cert/key. Test only on `127.0.0.1`. Modern browsers will warn about untrusted and possibly missing SAN; do not bypass warnings on a real site or claim a trusted certificate.
5. Compare HTTP vs HTTPS in diagram and explain how a real automated CA issuer proves domain control.

## 6. Build a version closer to the real thing

See official ACME/Certbot documentation for domain-validated public certificates. Real certificate automation needs domain control, secure key storage, scheduled renewal and observability.

**Where the mini platform stops:** No real trusted certificate, automated CA validation, ACME challenge, key vault, SAN handling or production renewal.

## 7. Troubleshooting and recovery

The default lab does not open port 443 or issue certificates; browser errors with homemade certs are expected. Do not use a self-signed certificate as proof of public identity.

If you edit generated assets, the registered hashes may no longer match. That is a **useful failure**: document exactly what changed; rerun `run SAC04` only if overwriting the disposable practice artifacts is acceptable. Never delete real files or override access restrictions merely to make a tutorial pass.

## 8. Independent learner challenge

Draw the provider's workflow, name at least **five components** it needs in production, implement or modify one small local behavior, execute the check, and write a five-row test table with **expected, observed, PASS/FAIL/NOT RUN, environment and correction**. Explain how a real user or customer could be harmed if the missing production safeguard were ignored. Use no private personal data or public network exposure.

## 9. Quick check and model answer

**Question:** Why is encrypting a connection insufficient if the browser cannot validate the server identity?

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

**Official reference:** https://letsencrypt.org/how-it-works/  
**Lab commands:** [COMMANDS.md](COMMANDS.md)  
**Next lesson:** [SAC05](SAC05.md)  
**Scope:** A classroom-safe miniature, not a substitute for legal review, production engineering, provider infrastructure or independent penetration testing.
