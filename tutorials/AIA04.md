# AIA04: AI APIs, Local Models, Retrieval and Basic Integration

**Module ID:** AIA04  
**Field / stage:** AIA · Applied AI and Generative AI  
**Prerequisites:** [AIA03](AIA03.md) and SDE02 or equivalent basic programming competence  
**Outcome:** Design and implement or simulate a minimal AI integration that keeps secrets out of client code, retrieves approved context and has a deterministic fallback.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Python/JavaScript or pseudocode, authorized API or local model, small approved document set.  
**Safety/ethics:** Never commit API keys. Use environment variables/secret stores. Use synthetic data and rate/cost limits.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> Putting an API key in frontend JavaScript is less 'AI integration' and more 'community-funded billing experiment.'

## 1. Why this matters

Applied AI becomes software engineering when a model is placed inside a real request flow. Inputs, retrieval, authentication, errors, cost and fallback all need explicit design.

## 2. Learning objectives

1. Compare hosted API and local-model trade-offs.
2. Keep secrets server-side.
3. Build a simple request/response boundary.
4. Explain retrieval-augmented generation conceptually.
5. Validate retrieved context.
6. Handle timeouts/rate/error states.
7. Provide non-AI or cached fallback.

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
| API | Interface allowing software to call another service. |
| Local model | Model executed on hardware controlled by the user/organization. |
| Retrieval | Selecting relevant context from a knowledge source. |
| Embedding | Numeric representation often used to compare semantic similarity. |
| RAG | Retrieval-augmented generation: retrieve context then use it in generation. |
| Fallback | Alternative behavior when AI is unavailable or unsuitable. |

## 5. Core ideas

### 1. Hosted versus local

Hosted services can reduce setup; local models can improve offline/control options but require hardware, packaging and maintenance.

### 2. Secret boundary

Browser/mobile clients should not contain private provider keys. Call protected server-side code or approved gateway.

### 3. Request validation

Limit input length/type, normalize expected fields and reject inappropriate data.

### 4. Retrieval

Chunk/search approved documents, return provenance, then instruct the model to answer from retrieved context.

### 5. Errors and budgets

Handle timeout, rate limits, unavailable model and cost ceilings as ordinary software states.

### 6. Fallback

Provide search, static FAQ, deterministic answer or human routing when the model cannot safely answer.

## 6. Guided activity: design a grounded course-guide API

1. Draw client → server → retrieval → model → validator → response.
2. Mark where the API/model credential lives.
3. Create a five-document fictional knowledge set.
4. For one question, select two relevant chunks manually or with a provided retriever.
5. Build a structured model request containing only approved context.
6. Define timeout/rate/error handling.
7. Define one deterministic fallback.
8. Test one unsupported question and ensure it does not invent an answer.

### Expected evidence

The design keeps credentials out of the client and has explicit retrieval provenance, validation and fallback states.

## 7. Repeat with different data or assumptions

Replace the hosted model with a local-model assumption and compare resource/privacy trade-offs.

## 8. Independent task: minimal AI integration

Implement or fully specify a tiny server-side AI feature using synthetic data, retrieval or approved context, error handling and fallback.

### Deliverables
- Architecture diagram.
- Secret-handling plan.
- Request/response schema.
- Retrieval/provenance example.
- Error/cost rules.
- Fallback.
- Three integration tests.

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

A strong solution treats the model as one fallible dependency inside an application, not as the application's security boundary.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| API key in client code | Keep it server-side. |
| RAG = guaranteed truth | Verify retrieved context/output. |
| No timeout handling | Add bounded failure path. |
| Every request sent to model | Use deterministic route when simpler. |
| No cost/rate plan | Set limits. |

## 12. Accessibility and low-resource alternatives

Provide pseudocode/manual retrieval for learners without suitable hardware. Local-model use is optional; low-resource alternatives should preserve the architecture lesson.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Architecture | 5 |
| Secret handling | 5 |
| Retrieval/provenance | 5 |
| Validation | 5 |
| Failure/cost handling | 5 |
| Fallback/tests | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if credentials are committed/exposed, untrusted content can freely override system policy, or the application has no usable failure path.

## 14. Quick review
1. Where should secret API keys live?
2. What is RAG?
3. Does retrieval guarantee truth?
4. Why validate inputs?
5. Why handle timeouts?
6. What is a fallback?

## 15. Current official references
- OWASP GenAI / LLM Top 10: https://genai.owasp.org/llm-top-10/
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework

## 16. Next step

**Previous / related:** [AIA03: Data Privacy, Hallucinations, Bias, Copyright and Safe Use](AIA03.md)  
**Next:** [AIA05: Evaluation, Failure Cases, Cost, Security and Monitoring](AIA05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, failure/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.