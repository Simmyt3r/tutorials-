# DEV04: Observability, Service Targets, Backups and Incident Triage

**Module ID:** DEV04  
**Track / level:** DEV · DevOps, DevSecOps and reliability · L4  
**Prerequisites:** [DEV03](DEV03.md), [DBE04](DBE04.md), [F03](F03.md)  
**Practical outcome:** Interpret privacy-safe logs and service metrics, calculate a simple error budget, define alert response and distinguish a backup from a verified restoration.  
**Estimated time:** 3–4 hours with independent practice  
**Access:** Free local commands when tools are installed; a computer is recommended; paper alternative below. Provider download may require internet.  
**Safety:** Use authorized, disposable local labs, synthetic data, no production credentials, no unauthorized availability tests.  
**Status:** Authored Markdown lesson; technical and novice-lab review pending  
**Last tested:** Not yet independently executed with learners, platform-specific behavior must be verified in a supervised lab.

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

**Text alternative:** flowchart TD
  Signal[Logs and metrics]  leads to  Detect{Threshold breached?}
  Detect  leads to |No| Review[Review trends]
  Detect  leads to |Yes| Triage[Confirm impact and affected users]
  Triage  leads to  Mitigate[Contain and restore service]
  Mitigate  leads to  Verify[Check health and data]
  Verify  leads to  Learn[Timeline and improvement].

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

**Author verification:** Markdown authored; classroom novice testing, tool-version review, and actual lab-run evidence remain open.
