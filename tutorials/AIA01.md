# AIA01: What AI Can and Cannot Do — Rule Systems vs Trained Models

**Module ID:** AIA01  
**Field / stage:** AIA · Applied AI and Generative AI  
**Prerequisites:** [FG](FG.md), [EG](EG.md) and [F10](F10.md)  
**Outcome:** Choose between a fixed rule, conventional software and a trained AI model for several tasks, explaining uncertainty and failure risk.  
**Estimated time:** 2–3 hours plus independent practice  
**Tools/access:** Paper task cards; optional authorized AI system for demonstration.  
**Safety/ethics:** No real sensitive data. Do not use toy demonstrations to justify high-impact automated decisions.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> AI is not one thing. A calculator, a spam classifier and a language model may all feel 'smart' to someone, but they fail for very different reasons.

## 1. Why this matters

Good applied AI begins with task selection. Many problems are safer and cheaper with deterministic rules; trained models are useful where patterns are difficult to encode explicitly but bring uncertainty and data dependence.

## 2. Learning objectives

1. Distinguish deterministic rules from trained models.
2. Recognize prediction/generation tasks.
3. Explain training/inference conceptually.
4. Explain probabilistic/uncertain outputs.
5. Identify tasks where AI is unnecessary.
6. Identify high-impact uses requiring stronger controls/human review.

## 3. Core model

~~~mermaid
flowchart LR
    Need[Need or task] --> Context[Gather context]
    Context --> Method[Choose method or tool]
    Method --> Output[Produce output]
    Output --> Verify[Verify with evidence]
    Verify --> Improve[Improve or escalate]
~~~

**Text alternative:** Begin with a real need, gather relevant context, choose a suitable method or tool, produce an output, verify it with evidence, then improve or escalate where needed.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Rule-based system | Software following explicitly programmed conditions. |
| Model | Learned mathematical system mapping inputs to outputs. |
| Training | Process of fitting model parameters using data. |
| Inference | Using a trained model to produce an output. |
| Generative AI | Model that generates new content such as text, images, audio or code. |
| Confidence/uncertainty | How certain a system or evaluator is about an output; not the same as truth. |

## 5. Core ideas

### 1. Rules

Tax = rate × amount or IF score >= threshold can be explicit and reproducible.

### 2. Trained models

Image classification or language generation learns patterns from data instead of hand-coding every rule.

### 3. Generative models

They create plausible outputs but do not inherently verify every factual claim.

### 4. Uncertainty

Model outputs can be wrong, inconsistent or biased even when fluent.

### 5. Task fit

Use AI when its benefits justify complexity; do not replace a simple reliable rule with a model for decoration.

### 6. High-impact decisions

Health, safety, finance, employment, rights and similar contexts require stronger governance, evidence and accountable human/domain review.

## 6. Guided activity: choose rules, software or AI for six tasks

1. Classify calculator total, password-format validation, crop-image suggestion, email drafting, fixed eligibility rule and medical diagnosis support.
2. For each, decide rule/conventional software/model/uncertain hybrid.
3. Explain why.
4. List one failure mode.
5. List what evidence is needed before use.
6. Mark any high-impact case requiring qualified human review.
7. Compare cost/complexity against a non-AI alternative.

### Expected evidence

The learner does not select AI merely because a task could technically use it and identifies stronger safeguards for high-impact cases.

## 7. Repeat with a different example

Use six different school/business tasks.

## 8. Independent task: AI task-fit matrix

Analyze eight fictional product features and decide where AI adds justified value, where rules are better and where automation should be limited.

### Deliverables
- Task matrix.
- Chosen approach.
- Failure mode.
- Human-review need.
- Non-AI alternative.
- Short recommendation.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Attempt] --> Evidence{Enough trustworthy evidence?}
    Evidence -->|No| Gather[Get better source, data or human review]
    Gather --> Evidence
    Evidence -->|Yes| Use[Use within stated scope]
    Use --> Check{Output acceptable?}
    Check -->|No| Correct[Correct, refuse, fallback or escalate]
    Check -->|Yes| Record[Record result and limitations]
~~~

**Text alternative:** Use a method only when evidence is sufficient. If not, gather better data or human review. After use, correct, refuse, fall back or escalate when the result is unacceptable, and always record limitations.

## 10. Model answer / checking guidance

A strong analysis includes at least one case where AI is rejected because a deterministic approach is clearer, safer or cheaper.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Anything automated called AI | Distinguish rules/models. |
| AI assumed smarter in every task | Compare alternatives. |
| Fluent output = verified fact | Verify. |
| Confidence score = probability of truth | Interpret carefully. |
| High-impact use treated like casual drafting | Add governance/human review. |

## 12. Accessibility, inclusion and offline alternatives

Use text, audio or visual task cards. Live AI access is optional; the reasoning can be demonstrated offline.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Rules/models distinction | 5 |
| Task fit | 5 |
| Failure reasoning | 5 |
| Uncertainty | 5 |
| Human review | 5 |
| Independent matrix | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner treats generative output as inherently factual or proposes unreviewed high-impact automated decisions from a toy model.

## 14. Quick review
1. What is a rule-based system?
2. What is training?
3. What is inference?
4. What is generative AI?
5. Why might AI be unnecessary?
6. Which uses need stronger human review?

## 15. Current official references
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework

## 16. Next step

**Previous / related:** [F10: AI Awareness and Responsible Use](F10.md)  
**Next:** [AIA02: Prompts, Structured Tasks, Grounding and Human Review](AIA02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, model guidance, troubleshooting, accessibility/offline alternatives and a 30-point rubric. Live learner/user validation remains pending.