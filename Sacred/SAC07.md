# SAC07: How Serverless Functions Receive Requests and Run Jobs

**Knowledge collection:** Sacred · Cloud Platforms, from internals to mini implementation  
**Real-world inspiration:** Vercel Functions, AWS Lambda and cloud function gateways  
**Prerequisites:** [Sacred Quick Start](README.md) and basic files/terminal operations  
**Outcome:** Explain the request/data/control plane and operate one reproducible local analogy.  
**Required tools:** Python 3.10+ standard library and a text editor; no payment, GPU, provider account or Docker for default route.  
**Status:** Authored implementation tutorial; actual learner/platform-specific compatibility checks pending.

## 1. What is really happening?

A function platform accepts code artifacts, isolates execution, routes an invocation, enforces quotas/timeouts and collects logs. Stateless invocation does not mean a function can never use databases; durable state belongs to external services. Here functions are three **hard-coded allowlisted** Python operations, not arbitrary user-supplied code.

Think of a service provider as a business that operates more than an app screen: it combines a **control plane** (who may provision, change and delete), a **data plane** (serving real requests), persistent assets or compute, and operational commitments. Compare each of these against the limits of the local demonstration.

## 2. Architectural picture

~~~mermaid
flowchart LR
 A[HTTP request]-->B[Function router]
 B-->C[Bounded runtime]
 C-->D[Result or failure]
 D-->E[Logs and limits]
~~~

**Text alternative:** A HTTP request  leads to B Function router  ; B leads to C Bounded runtime  ; C leads to D Result or failure  ; D leads to E Logs and limits . This is a teaching sequence, not a topology of a real provider's proprietary systems.

## 3. Exact mini-platform setup (no paid services)

Open Command Prompt/PowerShell (Windows) or Terminal (Linux/macOS) in the **Tutorials repository root**. Substitute `py` for `python` where Windows uses the Python launcher; substitute `python3` on Linux/macOS. Run commands **one at a time**:

~~~sh
python Sacred/lab.py run SAC07
python Sacred/lab.py check SAC07
python Sacred/lab.py invoke SAC07 slug
python Sacred/lab.py serve SAC07 --port 8765
~~~

Generated artifacts are under `Sacred/_work/SAC07/`; the important output is `functions.json`. The `_work` directory is excluded from version control. Keep the demonstration on loopback, using synthetic data only.

**Local viewing URL:** http://127.0.0.1:8765/api/slug?text=Hello%20World. For HTTP examples, Ctrl+C stops the server. Start only one server on the same port at a time.

## 4. What to inspect, with an answer

The sample slug `First Test App` becomes `first-test-app`; the HTTP endpoint `/api/slug?text=...` returns JSON.

Each check uses the actual files created by `run`; `check` verifies local file hashes and this lab's specific invariant. It does not prove security, high availability or cloud-provider feature parity.

## 5. Guided investigation and changed-example task

1. Open `functions.json`; inspect allowed function names `slug`, `count`, `upper`. These are named, pre-reviewed code paths.
2. Run the CLI invoke exercise and explain why `function('slug', text)` doesn't require a dedicated permanent process per request.
3. Visit `/api/count?text=one%20two%20three` and expect result 3; visit `/api/upper?text=practice` and expect `PRACTICE`.
4. Try `/api/unknown?text=x` and expect a not-found response; this is safer than evaluating arbitrary code supplied by HTTP callers.
5. Design real serverless controls: per-request identity, timeout, memory budget, input validation, no secret logs, concurrency and cost. Mark all as NOT IMPLEMENTED in the mini runtime.

## 6. Build a version closer to the real thing

Deploying real serverless code requires provider runtime support, scaling, environment variables, observability and egress permissions. The local router deliberately lacks production concurrency and billing.

**Where the mini platform stops:** No sandboxed user code, function build, cold-start behavior, autoscaling, tenant isolation, timeout enforcement or usage billing.

## 7. Troubleshooting and recovery

URL-encode spaces and inspect path parameters. The CLI command uses a fixed sample string, while HTTP query lets you test other dummy text.

If you edit generated assets, the registered hashes may no longer match. That is a **useful failure**: document exactly what changed; rerun `run SAC07` only if overwriting the disposable practice artifacts is acceptable. Never delete real files or override access restrictions merely to make a tutorial pass.

## 8. Independent learner challenge

Draw the provider's workflow, name at least **five components** it needs in production, implement or modify one small local behavior, execute the check, and write a five-row test table with **expected, observed, PASS/FAIL/NOT RUN, environment and correction**. Explain how a real user or customer could be harmed if the missing production safeguard were ignored. Use no private personal data or public network exposure.

## 9. Quick check and model answer

**Question:** Why should a function remain stateless even when the application needs data that lasts across requests?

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

**Official reference:** https://vercel.com/docs/functions  
**Lab commands:** [COMMANDS.md](COMMANDS.md)  
**Next lesson:** [SAC08](SAC08.md)  
**Scope:** A classroom-safe miniature, not a substitute for legal review, production engineering, provider infrastructure or independent penetration testing.
