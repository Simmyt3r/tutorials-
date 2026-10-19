# AIA-C: Applied AI Capstone — Build an AI-Assisted Tool with Tests, Limitations and Human Fallback

**Module ID:** AIA-C  
**Field:** AIA · Applied AI and Generative AI  
**Prerequisites:** AIA01–AIA05. AIA03–AIA05 remain required even if this capstone specification is authored before those lessons.  
**Assessment type:** AI-assisted prototype specification or implementation with evaluation evidence  
**Estimated time:** 4–8 hours  
**Outcome:** Build or specify a narrow AI-assisted workflow, evaluate it against expected behavior, document privacy/bias/copyright/security/cost limits and provide a reliable human/non-AI fallback  
**Tools:** Authorized model/API or local model where appropriate; a fully simulated model-output pack can be used for workflow/evaluation design  
**Safety:** Synthetic/public-safe data by default. Never expose credentials or confidential/sensitive records. High-impact decisions require accountable qualified human review.  
**Status:** Complete written capstone specification; AIA03–AIA05 and live model/system validation remain pending prerequisites  
**Reviewed:** 19 October 2026

> The capstone is not 'I connected an API and it answered a question.' Plumbing is useful. Evaluation is what tells us whether the water is safe to drink.

## 1. Choose a narrow task

Good examples:

- answer questions from an approved course guide;
- classify low-risk support requests for routing;
- draft a notice from supplied verified facts;
- summarize a synthetic meeting transcript;
- suggest tags for a fictional knowledge base;
- extract structured fields from synthetic documents.

Poor capstone scope includes autonomous medical, financial, legal, employment or safety decisions without the governance/domain controls such systems require.

## 2. Define expected behavior before implementation

Create:

- task statement;
- intended users;
- allowed data;
- non-AI alternative;
- expected output format;
- refusal/insufficient-evidence behavior;
- human-review triggers;
- success metrics/test cases.

## 3. Grounded workflow

~~~mermaid
flowchart LR
    User[User request] --> Validate[Validate and minimize input]
    Validate --> Evidence[Retrieve or supply approved context]
    Evidence --> Model[Model task]
    Model --> Check[Check output against rules and evidence]
    Check --> Human{Human review needed?}
    Human -->|Yes| Reviewer[Qualified reviewer or fallback]
    Human -->|No| Deliver[Deliver bounded output]
~~~

**Text alternative:** Validate and minimize the user's input, provide approved evidence, run the model task, check the output, route uncertain/high-impact cases to a human or fallback, and deliver only bounded reviewed output.

## 4. Minimum test set

Include at least:

- three normal cases;
- two ambiguous cases;
- two unsupported/out-of-scope cases;
- one malicious or prompt-injection-style instruction in supplied content where relevant;
- one privacy-sensitive case;
- one fallback/unavailable-model case.

Expected behavior must be written before scoring the model.

## 5. Evaluation

Score at least:

- factual/support accuracy;
- task completion;
- format adherence;
- unsupported-claim rate;
- appropriate abstention/escalation;
- latency/cost where relevant;
- consistency across repeated/variant prompts where relevant.

## 6. Safety and governance review

Before release, document:

- privacy/data handling;
- hallucination/factuality risk;
- bias/fairness risks;
- copyright/content-source risks;
- prompt/tool security risks;
- monitoring;
- model/version changes;
- rollback/fallback.

## 7. Human fallback

~~~mermaid
flowchart TD
    Output[Model output] --> Supported{Supported by evidence and within scope?}
    Supported -->|No| Human[Human review or deterministic fallback]
    Supported -->|Yes| High{High-impact consequence?}
    High -->|Yes| Human
    High -->|No| Deliver[Deliver with appropriate limits]
    Human --> Record[Record decision and feedback]
    Deliver --> Record
~~~

**Text alternative:** Unsupported or high-impact model outputs go to human review or a deterministic fallback. Only supported in-scope low-risk outputs are delivered directly, and all paths create feedback/evidence.

## 8. Required deliverables

- Task and non-AI alternative
- Data/privacy statement
- Prompt/system/task specification
- Grounding/retrieval design if used
- Output schema
- Test set and expected answers
- Evaluation report
- Failure-case log
- Human-review/fallback policy
- Cost/monitoring note
- Limitations statement
- Demo or simulated evidence

## 9. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| Task selection and non-AI comparison | 10 |
| Input/privacy controls | 10 |
| Grounding/task design | 15 |
| Evaluation/test quality | 20 |
| Failure and hallucination handling | 15 |
| Human fallback | 10 |
| Security/cost/monitoring | 10 |
| Documentation/limitations | 10 |
| **Total** | **100** |

**Suggested mastery:** 75/100 with no critical-condition failure.

## 10. Critical conditions

Do not pass if the learner:

- tests only successful examples;
- exposes real secrets or sensitive data unnecessarily;
- represents model output as verified fact without checking;
- removes human review from a high-impact use;
- forces answers when evidence is absent;
- omits a usable fallback;
- fabricates evaluation results.

## 11. Current official reference

- NIST AI Risk Management Framework and Generative AI Profile information: https://www.nist.gov/itl/ai-risk-management-framework

## 12. Completion

**Previous required modules:** [AIA01](AIA01.md) → [AIA02](AIA02.md) → [AIA03](AIA03.md) → [AIA04](AIA04.md) → [AIA05](AIA05.md)  
**Next:** Advanced AI integration/evaluation or AIR track after prerequisites  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written Applied AI capstone specification with grounded workflow, expected-behavior-first testing, safety/governance review, human fallback and a 100-point rubric. Live system validation remains pending.