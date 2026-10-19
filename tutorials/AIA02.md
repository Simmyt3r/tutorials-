# AIA02: Prompts, Structured Tasks, Grounding and Human Review

**Module ID:** AIA02  
**Field / stage:** AIA · Applied AI and Generative AI  
**Prerequisites:** [AIA01](AIA01.md) and [F12](F12.md)  
**Outcome:** Turn a vague request into a structured AI task, ground it in supplied evidence, evaluate the response and send unsupported cases to human review.  
**Estimated time:** 2–3 hours plus independent practice  
**Tools/access:** Authorized generative AI service or tutor-provided simulated outputs and evidence pack.  
**Safety/ethics:** Use synthetic or public-safe context. Do not paste credentials, confidential documents or sensitive personal data into public AI tools.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> A prompt can improve instructions. It cannot negotiate a peace treaty with missing evidence.

## 1. Why this matters

Applied generative AI works better when the task, source material, constraints and output format are explicit. Grounding reduces some errors but does not remove the need for evaluation and human accountability.

## 2. Learning objectives

1. Write a structured prompt.
2. Define expected output/schema.
3. Ground the task in supplied evidence.
4. Separate model instructions from source facts.
5. Create test cases.
6. Apply human-review/fallback rules.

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
| Prompt | Instructions/context provided to a model. |
| System instruction | Higher-level instruction controlling behavior in some model systems. |
| Grounding | Providing/retrieving trusted context for a model response. |
| Structured output | Output following a defined format/schema. |
| Evaluation | Checking output against expected criteria. |
| Human review | Accountable person verifies/handles cases beyond the model's safe scope. |

## 5. Core ideas

### 1. Task structure

State role only when useful, goal, context, constraints, format and what to do when evidence is missing.

### 2. Grounding

Tell the model to answer from supplied material and cite/point to it, but still verify.

### 3. Do not force answers

A useful workflow permits insufficient evidence or needs human review.

### 4. Structured output

JSON/table/fields can make downstream checking easier, but correct syntax does not guarantee correct facts.

### 5. Evaluation

Create expected answers and adversarial/ambiguous cases before deployment.

### 6. Human fallback

Define triggers: missing source, conflicting evidence, high-impact request, low confidence or policy boundary.

## 6. Guided activity: turn a vague FAQ prompt into a grounded task

1. Start with vague prompt: Answer student questions about this course.
2. Define allowed source: a fictional course guide.
3. Specify output fields: answer, source section, confidence/status.
4. Add rule: if not supported, return needs human review.
5. Create three normal questions and two unsupported questions.
6. Run through an authorized model or simulated outputs.
7. Verify every answer against the guide.
8. Record failures and revise the prompt/workflow.

### Expected evidence

Unsupported questions do not receive invented answers, and the evaluation records where human review is triggered.

## 7. Repeat with a different example

Use a product-support manual or agricultural FAQ evidence pack.

## 8. Independent task: grounded mini-assistant specification

Design a small AI-assisted workflow using one supplied document set. Include prompt, expected format, five tests and human fallback.

### Deliverables
- Task statement.
- Grounding sources.
- Prompt.
- Output schema.
- Five tests/expected behavior.
- Human-review triggers.
- Evaluation results.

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

A strong specification treats prompt engineering as one component of a controlled workflow, not a substitute for source quality, testing or accountability.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Long prompt with no evidence | Ground the task. |
| Model ordered never say I don't know | Permit fallback. |
| Valid JSON = correct answer | Verify content. |
| Tests created after deployment | Define beforehand. |
| Human review undefined | Set triggers/owners. |

## 12. Accessibility, inclusion and offline alternatives

Tutor-provided output cards allow offline participation. Structured formats should also be available in human-readable form for learners using assistive technologies.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Task structure | 5 |
| Grounding | 5 |
| Prompt/constraints | 5 |
| Structured output | 5 |
| Test design | 5 |
| Human fallback | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the workflow forces invented answers, exposes sensitive data or lacks a human path for unsupported/high-impact cases.

## 14. Quick review
1. What is grounding?
2. What should happen when evidence is missing?
3. Does structured output prove correctness?
4. Why define tests first?
5. What is human fallback?
6. Can prompt quality replace source quality?

## 15. Current official references
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- NIST Generative AI Profile information via AI RMF page: https://www.nist.gov/itl/ai-risk-management-framework

## 16. Next step

**Previous / related:** [AIA01: What AI Can and Cannot Do](AIA01.md)  
**Next:** [AIA03: Data Privacy, Hallucinations, Bias, Copyright and Safe Use](AIA03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, model guidance, troubleshooting, accessibility/offline alternatives and a 30-point rubric. Live learner/user validation remains pending.