# AIA05: Evaluation, Failure Cases, Cost, Security and Monitoring

**Module ID:** AIA05  
**Field / stage:** AIA · Applied AI and Generative AI  
**Prerequisites:** [AIA04](AIA04.md), [AIA03](AIA03.md) and basic software testing  
**Outcome:** Build a small evaluation suite for an AI feature, measure useful failure categories and define cost, security, monitoring and rollback rules.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Spreadsheet or script, saved synthetic test set, optional authorized AI endpoint/local model.  
**Safety/ethics:** Never evaluate with real secrets or harmful production actions. Red-team only systems/content you are authorized to test.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> If the evaluation set contains only examples the developer already knows the model handles, congratulations: the demo has been evaluated.

## 1. Why this matters

AI behavior varies with inputs, model versions and retrieved context. Release decisions need repeatable tests, failure categories, operational budgets and monitoring instead of screenshots of one impressive answer.

## 2. Learning objectives

1. Define measurable expected behavior.
2. Create normal/edge/adversarial tests.
3. Measure failures and abstentions.
4. Track model/prompt/data versions.
5. Estimate cost and latency.
6. Define monitoring, rollback and incident response.

## 3. Core model

~~~mermaid
flowchart LR
    Q[Question or objective] --> E[Evidence and assumptions]
    E --> M[Method or system]
    M --> T[Test]
    T --> D[Decision]
    D --> R[Record limits and next action]
~~~

**Text alternative:** Begin with a measurable objective, identify evidence and assumptions, choose a method or system, test it, make a decision, and record limitations and the next action.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Evaluation set | Examples with expected behavior used to measure a system. |
| Regression | Previously working behavior that gets worse after a change. |
| Abstention | System declines or routes a case instead of answering. |
| Latency | Time taken to produce a result. |
| Monitoring | Ongoing observation of system behavior/health. |
| Rollback | Return to a known safer version. |

## 5. Core ideas

### 1. Expected behavior first

Write what should happen before running the system.

### 2. Failure taxonomy

Track unsupported fact, wrong citation, unsafe compliance, format error, retrieval miss, timeout and inappropriate refusal separately.

### 3. Security tests

Include prompt injection, sensitive-input handling and tool/action authorization where relevant.

### 4. Cost and latency

Quality improvements that multiply cost or make the workflow unusably slow are real trade-offs.

### 5. Versioning

Record model, prompt, retriever/index and dataset versions so regressions can be reproduced.

### 6. Monitoring and rollback

Define signals, thresholds, ownership and a previous known-good fallback.

## 6. Guided activity: evaluate a 10-case grounded assistant

1. Create four normal cases, two unsupported cases, one ambiguous case, one prompt-injection case, one timeout/fallback case and one privacy case.
2. Write expected behavior before running.
3. Score factual support, correct abstention, format and source use.
4. Record model/prompt/retrieval version.
5. Calculate rough cost per 100 requests from a supplied fictional price table.
6. Define two monitoring alerts.
7. Define rollback criteria.
8. Write release/no-release recommendation.

### Expected evidence

The decision is based on the test set and known failure thresholds, not a single average or impressive example.

## 7. Repeat with different data or assumptions

Change the prompt/model version and run the same cases as a regression comparison.

## 8. Independent task: AI release evaluation report

Create a 15-case evaluation for a low-risk AI feature and issue a release recommendation with failure, security, cost and rollback evidence.

### Deliverables
- Test set.
- Expected results.
- Failure taxonomy.
- Scorecard.
- Cost/latency note.
- Security cases.
- Monitoring rules.
- Rollback/release decision.

## 9. Failure and recovery flow

~~~mermaid
flowchart TD
    Start[Run or review] --> Good{Evidence supports the claim?}
    Good -->|Yes| Scope[Check scope cost safety and limits]
    Good -->|No| Diagnose[Find data method or evaluation problem]
    Diagnose --> Revise[Change one justified component]
    Revise --> Retest[Retest against the same criterion]
    Retest --> Good
    Scope --> Record[Record result version and limitations]
~~~

**Text alternative:** Review the evidence. If it does not support the claim, identify the data, method or evaluation problem, change one justified component and retest. If it does, still check scope, cost, safety and limitations before recording the result.

## 10. Model answer / checking guidance

A strong evaluation includes failures the team hopes not to see and records individual case results so averages cannot hide severe errors.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Only happy paths | Add unsupported/adversarial cases. |
| Average score hides severe safety failure | Use critical conditions. |
| No version record | Log configuration. |
| Cost ignored | Budget it. |
| No rollback | Preserve known-good path. |

## 12. Accessibility and low-resource alternatives

Evaluation can be spreadsheet-based and run against prerecorded model outputs. Charts need text/table equivalents.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Test design | 5 |
| Failure taxonomy | 5 |
| Security cases | 5 |
| Cost/latency | 5 |
| Monitoring/versioning | 5 |
| Release/rollback decision | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if severe safety failures are averaged away, evaluation results are fabricated, or production release has no fallback/rollback for a model-dependent critical path.

## 14. Quick review
1. What is an evaluation set?
2. What is regression?
3. Why track abstention?
4. Why record versions?
5. What is rollback?
6. Why can an average score be misleading?

## 15. Current official references
- NIST AI RMF Generative AI Profile: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
- OWASP GenAI / LLM Top 10: https://genai.owasp.org/llm-top-10/

## 16. Next step

**Previous / related:** [AIA04: AI APIs, Local Models, Retrieval and Basic Integration](AIA04.md)  
**Next:** [AIA-C: Applied AI Capstone](AIA-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, failure/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.