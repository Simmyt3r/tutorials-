# SAC24: How Observability Platforms Collect Metrics, Logs and Traces

**Collection:** Sacred · Understand cloud platforms and build a small version  
**Platform comparison:** Prometheus, Grafana and OpenTelemetry-based platforms  
**Prerequisites:** [Sacred README](README.md) · [Exact command reference](COMMANDS.md)  
**Outcome:** Run a safe, small implementation, understand platform layers and document missing real-world safeguards.  
**Cost/access:** Default Python-standard-library route is local and free; optional cloud/Docker routes must be authorized and checked against current terms.  
**Time:** 3–6 hours (8–12 hours for the capstone)  
**Status:** Authored detailed guide. Provider account operations and independent learner testing are not asserted.

## 1. What the company actually provides

An observability system helps operators learn what a service is doing using logs, metrics and traces. Metrics are aggregations, logs are event records and traces follow request steps across services; each has cost, cardinality, retention and sensitive-data risks. Providers also need sampling, alert routing, dashboards and on-call. The mini writes **three synthetic events and static Prometheus-shaped counters**, not a live scraper or distributed tracing system.

**Every cloud service needs separate concerns:** provisioning and account management (**control plane**), serving user requests (**data plane**), durable assets or computations, security/identity, measurement, support, lifecycle management and reasonable cost controls. Your miniature covers only the mechanism named here.

## 2. System architecture

~~~mermaid
flowchart LR
 A[Application events]-->B[Logs and counters]
 B-->C[Metrics collector]
 C-->D[Dashboard]
 D-->E[Alerting]
 E-->F[Incident response and verification]
~~~

**Text equivalent:** A Application events  then B Logs and counters  ; B then C Metrics collector  ; C then D Dashboard  ; D then E Alerting  ; E then F Incident response and verification . It is a conceptual workflow, not a claim about any company's proprietary implementation.

## 3. Set up a mini version, exactly

From the **Tutorials repository root** run the following, one line at a time. On Windows replace `python` with `py` if that is your configured Python launcher; on Linux/macOS use `python3` if needed. Python 3.10+ is required.

~~~sh
python Sacred/lab.py run SAC24
python Sacred/lab.py check SAC24
~~~

**Result location:** `Sacred/_work/SAC24/`. Inspect `events.jsonl and metrics.txt`. This directory is local generated work and ignored by Git. No real account, domain, password, payment or GPU is required.


## 4. What successful verification means

Three synthetic JSONL lines; a metrics text file with three total requests and one error. Checker confirms event-line count.

`check` verifies the miniature's manifest hashes and a specific local invariant. It **does not** certify real platform access, application security, performance, production tenancy or external connectivity. Record actual version, output and PASS/FAIL/NOT RUN.

## 5. Guided practical, one operation at a time

1. Open `events.jsonl`: two `page_view` events and one `error` event with toy durations 12, 18 and 5 milliseconds.
2. Open `metrics.txt`: `sacred_requests_total 3` and `sacred_errors_total 1`; compute illustrative error fraction 1/3≈33.3% **for these three synthetic events**, not a live error rate.
3. Explain why counters aggregate over time and a gauge represents current level. High-cardinality labels like raw user IDs can make metrics expensive and expose privacy.
4. Write three fields that a trace span could include: trace ID, parent span ID, operation duration, while excluding auth token and full private request payload.
5. Design service-level objective with a measured window only after real traffic exists. A few toy events cannot justify a service availability claim.
6. Propose alert rule: repeated 5xx within a real monitored window, with owner and escalation. A failure count alone is not meaningful without total requests and time.
7. Create a little paper dashboard table with period, requests, errors, latency p50/p95 (NOT MEASURED in toy), and recent deployments.
8. Explain difference between logging a failed request and diagnosing root cause. Link metrics to traces/logs only with authorization and redaction.
9. For a closer self-hosted stack, follow official Prometheus and Grafana local installation/container guides and expose scrapes on trusted localhost; protect dashboards with proper login before any network access.
10. Conduct an incident drill: apparent error spike after version update; compare before/after, verify instrumentation, consider rollback and record lessons.

## 6. Common problems and how to recover

Metrics appear inconsistent after editing only one file: this demo is not dynamically aggregating counters. A real exporter must compute values from the same event stream.

Treat generated `_work` as disposable. If a practice edit breaks the checksum, describe why before running `python Sacred/lab.py run SAC24` again. This reset may overwrite only the synthetic working artifacts, not a production application.

## 7. What the real platform has that this one lacks

No OpenTelemetry SDK, scrape scheduling, time-series database, Grafana visualization, alert engine, traces, label governance or monitored real service.

For a real public product, require isolation, credential management, auditable access control, monitoring, backups, policies, independent testing and an approved owner. Never expose this mini service through port forwarding or a public tunnel.

## 8. Independent assignment

Design metrics/logging stack for a fictional two-endpoint tutorial site with four metrics, retention, privacy redaction, two alerts and incident response.

**Submission format:** A Markdown report with diagram and its text alternative, actual files/console evidence if created, at least six tests (expected, observed, PASS/FAIL/NOT RUN), one failure investigation and an explanation of what is still simulated. A hypothetical plan cannot earn hands-on execution marks.

## 9. Self-test with answer guidance

**Question:** What is wrong with claiming 99.99% uptime when you only measured a few manually sent test requests?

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

**Documentation:** https://prometheus.io/docs/introduction/overview/  
**Next:** [SAC25](SAC25.md)  
**Lab index:** [Sacred README](README.md)

**Current-platform note:** Service features, plans, pricing, APIs and documentation can change. Confirm official requirements before using actual cloud services or creating paid resources.
