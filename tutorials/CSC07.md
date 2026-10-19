# CSC07: Security, Reliability, Testing and Responsible Computing

**Module ID:** CSC07  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [CSC06](CSC06.md), [I10](I10.md) and [F02](F02.md)  
**Outcome:** Defend a small system design by identifying assets, failures, tests, security controls and responsible-computing trade-offs.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper architecture, test table or small local program; no offensive tooling.  
**Safety/ethics:** Only defensive, authorized examples. Do not probe, exploit or bypass systems you do not own or have permission to test.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 19 October 2026

> A system that works perfectly until somebody mistypes, disconnects, retries, loses power or behaves maliciously is an unusually optimistic system.

## 1. Why this matters

Correct algorithms are only one part of trustworthy computing. Real systems need security boundaries, failure handling, testing, recovery and ethical consideration of the people affected.

## 2. Learning objectives

1. Identify assets and trust boundaries.
2. Describe likely accidental and malicious failures.
3. Design normal, boundary and failure tests.
4. Use least-privilege and validation concepts.
5. Plan backup/recovery and observability.
6. Explain responsible-computing trade-offs.

## 3. Core model

~~~mermaid
flowchart LR
    Q[Question or requirement] --> D[Data or design evidence]
    D --> M[Method]
    M --> O[Output]
    O --> V[Verify]
    V --> C[Communicate limits and next action]
~~~

**Text alternative:** Start from a clear question or requirement, gather data or design evidence, choose a method, produce an output, verify it, then communicate the limitations and next action.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Asset | Data, capability or service worth protecting. |
| Threat | Potential cause of harm. |
| Vulnerability | Weakness that can be exploited or triggered. |
| Least privilege | Grant only the access required for a task. |
| Reliability | Ability to deliver intended service under expected conditions/failures. |
| Observability | Evidence such as logs/metrics helping operators understand system state. |

## 5. Core ideas

### 1. Security starts with assets

Identify what matters: accounts, records, payments, availability or privacy.

### 2. Trust boundaries

Browser, server, database and external services should not blindly trust input from another boundary.

### 3. Testing beyond success

Include invalid input, duplicates, retries, timeouts, concurrent requests and unavailable dependencies.

### 4. Least privilege

A component should not receive more permissions than it needs.

### 5. Reliability and recovery

Backups, idempotency, retries, timeouts and graceful degradation depend on the system and failure mode.

### 6. Responsible computing

Consider privacy, accessibility, fairness, energy/resource use, misuse and who bears the cost of failures.

## 6. Guided activity: defend a fictional student-submission service

1. Draw user → web app → server → database → storage.
2. List four assets.
3. Mark two trust boundaries.
4. List three accidental failures and two malicious/abusive scenarios.
5. Create eight tests including duplicate submit, oversized file, timeout and unauthorized access.
6. Add least-privilege and input-validation controls.
7. Add one backup/recovery plan.
8. Write one privacy/accessibility trade-off and mitigation.

### Expected evidence

The learner connects tests and controls to specific assets/failures instead of using vague security words.

## 7. Repeat with different data or assumptions

Use a small booking or payment-request service.

## 8. Independent task: design defense note

Choose a small fictional system and produce a defensive design review covering security, reliability, tests and responsible-computing implications.

### Deliverables
- Architecture/trust boundaries.
- Asset list.
- Threat/failure table.
- Test plan.
- Controls.
- Recovery/observability plan.
- Responsible-computing note.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Inspect result] --> Good{Accurate, ethical and useful?}
    Good -->|Yes| Record[Record evidence and limitations]
    Good -->|No| Diagnose[Identify data, method or communication problem]
    Diagnose --> Fix[Correct one justified issue]
    Fix --> Retry[Re-run and re-check]
    Retry --> Good
~~~

**Text alternative:** Inspect the result. If it is inaccurate, unethical or not useful, identify whether the problem comes from the data, method or communication, correct one justified issue and re-check.

## 10. Model answer / checking guidance

A strong design accepts that failures will happen and defines evidence/recovery rather than claiming the system is secure because input validation exists.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Security = strong password only | Protect full system boundaries. |
| Only malicious failures considered | Include accidents/dependencies. |
| Only happy-path tests | Test failure/retry. |
| Logs contain secrets | Minimize/redact sensitive data. |
| Availability sacrificed without considering users | Explain trade-off. |

## 12. Accessibility and low-resource alternatives

Diagrams need text alternatives. Security/reliability reasoning can be done entirely offline with fictional architectures.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Assets/boundaries | 5 |
| Threat/failure reasoning | 5 |
| Tests | 5 |
| Security controls | 5 |
| Reliability/recovery | 5 |
| Responsible computing | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner proposes unauthorized exploitation as testing, ignores obvious sensitive-data exposure, or cannot map a control to a specific risk.

## 14. Quick review
1. What is an asset?
2. Threat versus vulnerability?
3. What is least privilege?
4. Why test retries/timeouts?
5. What is observability?
6. What does responsible computing add beyond technical correctness?

## 15. Next step

**Previous / related:** [CSC06: Operating Systems, Concurrency, Networking and Databases in Context](CSC06.md)  
**Next:** [CSC-C: Computer Science Capstone](CSC-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.