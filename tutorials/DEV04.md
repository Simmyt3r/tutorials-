# DEV04: Observability, Service Targets, Backups and Incident Triage

**Module ID:** DEV04  
**Track / level:** DEV · DevOps, DevSecOps and reliability · L4  
**Prerequisites:** [DEV03](DEV03.md), [DBE04](DBE04.md), [F03](F03.md)  
**Practical outcome:** Interpret privacy-safe logs and service metrics, calculate a simple error budget, define alert response and distinguish a backup from a verified restoration.  
**Estimated time:** 3–4 hours with independent practice  
**Access:** Free local commands when tools are installed; a computer is recommended; paper alternative below. Provider download may require internet.  
**Safety:** Use authorized, disposable local labs, synthetic data, no production credentials, no unauthorized availability tests.  
**Status:** Written lesson with scoped local verification; container, platform and novice review pending  
**Last tested:** 28 October 2026, selected local Git/Python/HTTP/SQLite routes; see verification record. No independent learner or container execution claimed.

## 1. What you will learn

Interpret privacy-safe logs and service metrics, calculate a simple error budget, define alert response and distinguish a backup from a verified restoration.

## 2. Map of the workflow

~~~mermaid
flowchart TD
  Signal[Logs and metrics] --> Detect{Threshold breached?}
  Detect -->|No| Review[Review trends]
  Detect -->|Yes| Triage[Confirm impact and affected users]
  Triage --> Mitigate[Contain and restore service]
  Mitigate --> Verify[Check health and data]
  Verify --> Learn[Timeline and improvement]
~~~

**Text alternative:** Use logs and metrics to decide whether an alert is justified, identify affected users, mitigate the incident, verify recovery and record improvements.

## 3. Key vocabulary

| Term | Meaning | Example |
| --- | --- | --- |
| Log | Timestamped event with relevant context | request failed at 10:12 |
| Metric | Count or measurement over time | successful requests / total |
| SLI | Indicator of measured service behavior | request success rate |
| SLO | Internal target for an SLI | 99.9 percent monthly |
| Error budget | Allowed missed target within a window | 0.1 percent of window |
| Restore test | Demonstration that a backup can be used | verified recovery in a lab |

## 4. Why this matters

A service may look "up" while requests are failing. Logs and metrics help identify **what happened**, not merely that something happened. An incident response plan protects people by keeping evidence, assigning ownership and verifying recovery.

## 5. Guided lab: work through synthetic signals

Suppose a fictional service recorded 9,990 successful requests and 10 unsuccessful requests over a test interval:

~~~text
2026-10-19T09:00Z INFO  request_id=abc1 route=/health status=200 duration_ms=15
2026-10-19T09:01Z ERROR request_id=abc2 route=/submit status=503 duration_ms=900
2026-10-19T09:02Z INFO  request_id=abc3 route=/submit status=200 duration_ms=80
~~~

Do not log passwords, tokens, complete payment details, or users' sensitive records. In a production design, **request identifiers** should be random/non-sensitive and retention limited.

Calculate success rate:

~~~text
success rate = successful / total × 100
             = 9990 / (9990 + 10) × 100
             = 99.9%
~~~

If the SLO is **99.9% per 30-day, 43,200-minute window**, a *time-based* availability error budget is `43,200 × 0.001 = 43.2 minutes` (43 minutes 12 seconds). **Do not mix** this time budget with a request-based success SLI: a request-based budget would permit 10 failed requests per 10,000, given equal weighting. These are different definitions.

## 6. Guided monitoring and incident worksheet

1. Define the user-facing question: "Can a learner submit their practice work?"
2. Select an SLI: successful valid submissions / all valid submission attempts.
3. Define how retries, maintenance windows and missing monitoring data are treated.
4. Draft an alert rule for a **synthetic** series of failed submissions, then assign who acknowledges it.
5. Draft a five-part incident note: detection time, scope, mitigation, verification, next actions.
6. For a stateful service, outline encrypted backup storage, retention, access restrictions and a **non-production restore test** with a verifiable record.

### Supplied alert windows and incident card

These invented five-minute windows count valid submission attempts, with every retry counted as a separate attempt. Treat missing telemetry as unknown, not zero failures. An illustrative lab rule alerts when failures exceed 1% in **two consecutive complete windows**, each with at least 100 attempts; alert immediately to the monitoring owner when a window is missing. This is a teaching threshold, not a production paging recommendation.

```csv
window,successes,failures
09:00,198,2
09:05,190,10
09:10,180,20
09:15,,
09:20,199,1
```

Answer: 09:00 is exactly 1% failure and does not breach the strict `>1%` rule; 09:05 is 5%; 09:10 is 10%, so the second consecutive breach triggers at the end of that window (09:15). The 09:15 window is unknown, resets this consecutive-window evaluation and raises a telemetry investigation. At the end of 09:20's window the rate is 0.5%; one good window alone is not full incident closure. Known windows contain 800 attempts and 33 failures: observed success is 767/800=95.875%. Do not call this the full 25-minute service SLI because one window is missing. At a 99% request-success target the known-window allowance is eight failures and observed excess is 25; this is separate from any time-based budget.

Incident worksheet (all times fictional): detection=09:15; scope=submission failures, read-only browsing not yet checked; owner=lab operator; evidence=two complete breached windows; immediate action=stop candidate rollout and compare release/configuration; mitigation=restore known-good artifact if compatible; verification=smoke test, submission result and data checks, then the predeclared observation window; follow-up=repair telemetry and investigate dependency errors. Record each item as observed, inferred or unknown in a live drill. Three sample log lines above do not prove the 10,000-request aggregate.

For response-time practice use sorted synthetic milliseconds `10,20,30,40,50,60,70,80,90,100`. With the declared nearest-rank method p95 uses position `ceil(0.95*10)=10`, so p95=100 ms. Other interpolation conventions can differ: name the method and sample size. For restoration evidence execute the isolated SQLite drill in [DEV05](DEV05.md); log timestamps, integrity result and expected recovered rows. The static-site restart alone supplies no stateful recovery evidence.

## 7. Independent task

Use this invented series of valid requests: successes = 198, failures = 2. Calculate the success rate and allowed failures for a 99% request-success SLO over that sample. Write the alert/response steps and a minimal safe log format.

## 8. Answer key

`198 / 200 × 100 = 99%`. At a 99% success SLO, 2 failures out of 200 meet the target exactly. Log example: timestamp, random request ID, coarse route, status, latency, service version; redact personal/sensitive payloads. A backup report alone is not a tested restore.

## 9. Failure and recovery

| Symptom | Response |
| --- | --- |
| 500/503 surge | Confirm scope, verify release and dependencies, mitigate under change policy |
| No logs during outage | Check collection health and avoid concluding "no incident" |
| Backup exists but will not open | Treat restore capability as **unverified**, correct backup strategy |
| Alert fires for one harmless blip | Review signal/window to reduce noise without hiding serious failures |

## 10. Mini-project

Create an observability scorecard for a fictional digital library: availability, submission success, response-time percentile, deployment marker, owner, alert threshold and one controlled incident. Include privacy/retention rules.

## 11. Knowledge check with answers

1. **SLI versus SLO?** Measurement versus target.
2. **Are request- and time-based budgets interchangeable?** No.
3. **What makes a restore verified?** Actually recovering and checking usable data in a controlled environment.
4. **What is an incident timeline?** Evidence-backed ordered events and actions.
5. **Should logs contain tokens?** No; prevent and redact leakage.

## 12. Offline alternative

All calculations and incident notes can be completed on paper; state clearly that monitoring and restoration were simulated.

## 13. Assessment rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains the concept and boundary | 5 |
| Follows the guided task or accurate simulation | 5 |
| Repeats independently with changed data | 5 |
| Records valid observable evidence | 5 |
| Diagnoses mistakes and outlines recovery | 5 |
| Handles safety, privacy and communication | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30; **critical condition:** never mark mastery if it relies on fabricated execution/restore evidence or unsafe access. Accessible paper reasoning may demonstrate concepts but cannot prove successful live deployment or restoration.

## 14. Recap and onward path

**Previously:** [DEV03](DEV03.md), [DBE04](DBE04.md), [F03](F03.md)  
**Next:** [DEV05](DEV05.md)  
**Capstone:** [DEV-C](DEV-C.md) (requires all DEV01–DEV05)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Further reading:**
- [GitHub Actions and workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Docker official documentation](https://docs.docker.com/)
- [Python standard library](https://docs.python.org/3/library/)

**Author verification:** See the scoped verification record below. Independent novice/platform validation remains pending.



**Verification record (28 October 2026):** Executed local Git tagging, placeholder ignore checks and heading-change revert; five strict calculator tests plus a deliberately failing assertion; ZIP rebuild equality, unpacked tests and dirty-source build refusal; loopback HTTP A/B markers, wrong-marker and stopped-server failures; and the isolated SQLite integrity/row/compatibility restore drill. Checked supplied metric arithmetic, Python syntax and Markdown fences. Docker is unavailable in the verification environment: image build/run, container networking, hosted Actions execution, independent novice use and cross-platform behavior remain unverified. The local HTTP route is not container evidence.
