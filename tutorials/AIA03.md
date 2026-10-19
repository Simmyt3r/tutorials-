# AIA03: Data Privacy, Hallucinations, Bias, Copyright and Safe AI Use

**Module ID:** AIA03  
**Field / stage:** AIA · Applied AI and Generative AI  
**Prerequisites:** [AIA01](AIA01.md), [AIA02](AIA02.md), [I10](I10.md) and [DCL04](DCL04.md)  
**Outcome:** Review an AI-assisted workflow for privacy, unsupported claims, bias, copyright/source risk and unsafe over-reliance, then add concrete controls.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Tutor-provided prompts/outputs or an authorized AI system; synthetic/public-safe data only.  
**Safety/ethics:** Never paste passwords, private IDs, confidential customer records or sensitive personal data into a public AI service for practice.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> The model sounding confident is not one of the recognised methods of evidence verification.

## 1. Why this matters

Generative AI can expose data, invent claims, reproduce harmful patterns or create licensing/source problems. Safe use requires controls before, during and after model output.

## 2. Learning objectives

1. Minimize sensitive input.
2. Identify hallucination/unsupported-claim risk.
3. Recognize bias/fairness concerns.
4. Distinguish source/copyright questions.
5. Design human-review and abstention paths.
6. Document safe-use boundaries.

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
| Hallucination | Plausible-looking output not supported by reliable evidence. |
| Bias | Systematic pattern that can unfairly disadvantage or misrepresent people/groups. |
| Data minimization | Using only the information needed for the task. |
| Prompt injection | Instruction embedded in untrusted content that attempts to redirect model behavior. |
| Copyright | Legal rights governing many original works. |
| Human oversight | Accountable review or intervention by people. |

## 5. Core ideas

### 1. Privacy starts before the prompt

Remove unnecessary names, IDs, credentials, secrets and sensitive context before sending data to a model.

### 2. Hallucination is a workflow problem

Grounding and citations can help, but outputs still need verification against trusted sources.

### 3. Bias needs tests

Do not rely on vague claims of fairness. Compare outputs across relevant synthetic scenarios and document limits.

### 4. Copyright/source care

Generated content can raise questions about source material, attribution and reuse. Verify externally supplied content and follow applicable rights/licensing rules.

### 5. Prompt injection and untrusted content

Retrieved documents, webpages or user input can contain instructions that should be treated as data, not automatically obeyed.

### 6. Human fallback

High-impact, conflicting or unsupported cases should move to qualified review or a deterministic safer route.

## 6. Guided activity: risk-review a fictional AI scholarship assistant

1. Inspect a prompt containing student name, phone, NIN and scholarship question.
2. Remove fields not required for the answer.
3. Review three fictional model outputs and mark unsupported claims.
4. Compare outputs for two synthetic applicants differing only in an irrelevant characteristic.
5. Identify a copied-looking passage that needs source/licensing verification.
6. Add a rule that untrusted document instructions cannot override the task policy.
7. Write human-review triggers.
8. Produce a safe-use notice for users.

### Expected evidence

The revised workflow sends less data, rejects unsupported claims, adds fairness checks and clearly defines when a human must take over.

## 7. Repeat with different data or assumptions

Use a fictional customer-support or agricultural FAQ workflow.

## 8. Independent task: AI risk register

Review one small AI-assisted feature and create a privacy, hallucination, bias, copyright/source and security risk register with controls.

### Deliverables
- Data-flow/minimization note.
- Unsupported-claim test.
- Bias test scenarios.
- Copyright/source check.
- Prompt-injection control.
- Human-review triggers.
- User-facing limitation statement.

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

A strong risk review converts broad concerns into testable controls and does not claim that a single prompt or disclaimer eliminates risk.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Privacy handled by telling model be private | Minimize/secure data outside the model. |
| Citation treated as proof | Open/check source. |
| Bias assessed from one example | Use comparative tests. |
| All retrieved text trusted as instruction | Separate data from trusted instructions. |
| Copyright ignored because AI generated it | Check intended use/source obligations. |

## 12. Accessibility and low-resource alternatives

Risk-analysis scenarios can be completed offline with supplied outputs. User notices should be readable, accessible and available in appropriate language.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Privacy | 5 |
| Hallucination/factuality | 5 |
| Bias/fairness | 5 |
| Copyright/source | 5 |
| Security/prompt injection | 5 |
| Human review | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner exposes real secrets/sensitive data, knowingly presents unsupported AI output as verified fact, or removes human review from a high-impact case.

## 14. Quick review
1. What is hallucination?
2. What is data minimization?
3. Why test bias comparatively?
4. What is prompt injection?
5. Does a citation prove a claim?
6. When should human review trigger?

## 15. Current official references
- NIST AI RMF Generative AI Profile: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
- OWASP GenAI / LLM Top 10: https://genai.owasp.org/llm-top-10/

## 16. Next step

**Previous / related:** [AIA02: Prompts, Structured Tasks, Grounding and Human Review](AIA02.md)  
**Next:** [AIA04: AI APIs, Local Models, Retrieval and Basic Integration](AIA04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, failure/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.