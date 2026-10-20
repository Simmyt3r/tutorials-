# NET-T05: Health Checks and Logs: Monitor a Safe Test Service

**Module ID:** NET-T05  
**Track:** NET practical network and operations tool lab · Level 4  
**Prerequisites:** [NET04](NET04.md), [NET-T04](NET-T04.md)  
**Outcome:** Safely inspect a network or local service and explain observations with no unauthorized operations.  
**Time:** 4–6 hours  
**Status:** Authored Markdown. Actual hardware/tool behavior and novice testing pending.  
**Security:** Only use owned/approved practice devices and data; redact IPs/secrets/identifiers from shared outputs.

## 1. Everyday problem and tool use

These labs teach diagnosis on a test system. A command listed in Markdown is not proof a device actually ran it; the learner must show observed results and retain a safe recovery route.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Define test service]-->B[Check homepage response]
 B-->C[Check body or feature]
 C-->D[Record timed status]
 D-->E{Failure?}
 E-->|Yes|F[Inspect logs and rollback]
 E-->|No|G[Document normal baseline]
~~~

**Text alternative:** Start with permitted environment, perform only read-only or scoped actions, inspect actual result, understand failures and record evidence without sensitive material.

## 3. Plain-language vocabulary

Health check tests expected behaviour; uptime is time service meets a defined operational criterion; response time is observed latency; log is event record; alert triggers investigation; availability claim needs reliable measurement period.

## 4. Beginner walkthrough

1. Work with a local server from NET-T04 on 127.0.0.1:8080, or a fictional paper response if Docker is unavailable. Never monitor or stress someone else's server without authorization.
2. Define expected outcome: root route loads with HTTP 200 and a recognizable expected page body. A TCP open port alone cannot prove the application actually works.
3. If local server is running, use a browser and optional curl:

~~~sh
curl -I http://127.0.0.1:8080/
curl -sS -o /dev/null -w "%{http_code}
" http://127.0.0.1:8080/
~~~

4. The first command asks for response headers and second prints HTTP status code. Your installed curl/platform quoting may vary, so record actual output. nginx root in a standard image usually returns 200, but never assume if configuration changed.
5. Write check log with timestamp, exact target, expected code, observed code, duration if measured, check method and operator. Do not manufacture uptime percentages from one request.
6. Simulate a controlled failed check on an **unused local port** such as 127.0.0.1:8099. Connection refused is different from server returning HTTP 500; identify the difference.
7. Inspect only your practice server's logs (docker logs netlab-nginx if running) and avoid exposing sensitive request paths or secret tokens. Application logs and infrastructure logs answer different questions.
8. Calculate fictitious monthly uptime: if a toy 30-day month had 30 minutes of observed downtime, availability = (43200−30)/43200×100 ≈ **99.93%**. This is sample math, not measured actual uptime.
9. Define alert escalation: first verify signal, then inspect recent changes, notify owner, roll back an approved release if necessary, and verify recovery. An unowned service must not be changed.
10. Plan a safe backup and restoration record; monitoring cannot replace backups, security audits or independent user acceptance tests.
11. For a real periodic checker, choose modest frequency and respect service resource/terms. No real persistent monitoring task is created by this lesson.

## 5. Guided variation

A health check returns 200 but displays the wrong site. Explain why body/content check and hostname routing are essential beyond status code.

## 6. Independent task

Create a six-row health-check log for synthetic statuses 200, 200, 500, connection-refused, 200, 200, distinguish HTTP error from network failure, and propose an alert/rollback runbook.

**Submit:** command/procedure log, safe redacted output if executed, version and environment, expected-vs-observed checks, a text diagram alternative and a NOT RUN label for unavailable steps.

## 7. Answer key

HTTP 500 is a server response; connection refused has no HTTP status. Fictional 30-minute downtime over 30 days yields about 99.93%, assuming continuous fully observed time.

## 8. Troubleshooting and safe recovery

HEAD route unsupported → use GET; logs include tokens → redact; empty output read as success → verify exit code; alerts repeatedly noisy → tune threshold; public flood of requests → stop.

## 9. Review questions and answers

Does 200 guarantee correct feature? No. Is connection refused a 500? No. Why compare body? Detect wrong service. Is 99.93% sample measured? No. Does monitoring replace backups? No.

## 10. Rubric (30 points)

| Criterion | Marks |
| --- | ---: |
| Tool boundaries and concepts | 5 |
| Guided or marked simulation | 5 |
| Independent variant | 5 |
| Correct evidence and interpretation | 5 |
| Error recovery and minimal privilege | 5 |
| Privacy, accessibility and clarity | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30. Paper task is not a verified network/tool operation.

## 11. Offline and low-resource route

Read mock outputs, diagram interfaces and perform arithmetic on paper. When packet capture, Docker or network access is disallowed, do not circumvent security. Use permitted instruction and label actual tool practice pending.

## 12. Next and official reading

**Next:** [OPS01](OPS01.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://docs.docker.com/reference/cli/docker/container/logs/

**Editorial boundary:** These instructions are authored rather than actually executed against users' devices or services.
