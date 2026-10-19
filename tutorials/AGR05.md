# AGR05: Offline-First Mobile Delivery, Accessibility and Farmer Feedback

**Module ID:** AGR05  
**Field / stage:** AGR · Agricultural Technology and Digital Extension  
**Prerequisites:** [AGR01](AGR01.md) through [AGR04](AGR04.md), plus [E09](E09.md)  
**Outcome:** Design and test a small offline-first advisory flow that uses accessible/local-language content, records feedback and escalates uncertain advice.  
**Estimated time:** 2–3 hours plus independent practice  
**Tools/access:** Paper/mobile prototype, offline media pack or simple PWA mock-up; no paid service required.  
**Safety/ethics:** Use fictional farmer data. Advisory content must be pre-reviewed or clearly marked as draft. Do not let offline mode silently turn stale or uncertain advice into authoritative guidance.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> An agricultural app that works perfectly only on fast internet beside the developer's desk has achieved a very selective understanding of agriculture.

## 1. Why this matters

Digital extension often reaches people with intermittent connectivity, shared devices, limited data budgets and different literacy/language needs. Offline delivery, clear content ownership and two-way feedback are core design concerns.

## 2. Learning objectives

1. Design a useful offline flow.
2. Cache/store essential approved content.
3. Show freshness/version status.
4. Support local-language and accessible presentation.
5. Collect farmer feedback offline.
6. Sync safely and escalate uncertain cases.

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
| Offline-first | Core workflow remains useful without network access. |
| Cache | Locally stored copy of data/content. |
| Freshness | How current the advisory content is. |
| Sync queue | Records waiting to upload when connectivity returns. |
| Feedback loop | Way farmer response reaches the service/provider. |
| Content owner | Person/organization responsible for advisory accuracy and updates. |

## 5. Core ideas

### 1. Offline content

Essential crop/livestock guidance should be available without a live connection where the design requires it.

### 2. Freshness

Show last-updated date/version for time-sensitive advice; stale content should not masquerade as current.

### 3. Local language and audio

Text, audio, icons and simple navigation can improve access, but translations need review.

### 4. Two-way extension

Farmers should be able to correct records, report outcomes and request expert support rather than only receive broadcast messages.

### 5. Sync

Queue feedback locally and retry later without duplicate submissions or data loss.

### 6. Escalation

Low confidence, dangerous symptoms or requests for high-impact treatment should route to qualified human review.

## 6. Guided activity: prototype a maize advisory card that works offline

1. Define one narrow advisory topic using tutor-approved facts.
2. Create an English and local-language label set or placeholder translation marked for review.
3. Add a last-updated date and content-owner field.
4. Create text plus optional prerecorded audio/pictogram route.
5. Simulate airplane/offline mode with content still available.
6. Add Was this useful? plus report/correct/request-officer actions.
7. Queue feedback locally.
8. Reconnect and simulate a safe sync with no duplicate feedback.

### Expected evidence

The prototype remains useful offline, exposes freshness/ownership and creates a two-way feedback/escalation path.

## 7. Repeat with a different example

Use a livestock record/checklist with a different language/access requirement.

## 8. Independent task: offline extension mini-prototype

Design a 4–6 screen or paper-card flow for one fictional agricultural extension task, including offline use, accessibility, feedback and human escalation.

### Deliverables
- User/task statement.
- Offline content map.
- Freshness/version rule.
- Language/access route.
- Feedback/sync flow.
- Escalation rule.
- Usability observations.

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

A strong design degrades gracefully, labels stale/uncertain content and does not require a farmer to be online at the exact moment an observation is recorded.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Offline means old content forever | Track version/freshness. |
| One-way broadcast | Add feedback. |
| Translation assumed correct | Review it. |
| Sync creates duplicates | Use stable IDs/queue state. |
| Expert escalation hidden | Make it obvious. |

## 12. Accessibility, inclusion and offline alternatives

Support large controls, audio/text alternatives, local language, low-data delivery and assisted use. Paper/SMS/voice routes can complement smartphones where appropriate.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Offline flow | 5 |
| Freshness/content ownership | 5 |
| Language/accessibility | 5 |
| Feedback | 5 |
| Sync reliability | 5 |
| Human escalation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the design loses offline data, hides stale content, or gives high-impact advice with no expert escalation path.

## 14. Quick review
1. What is offline-first?
2. Why show content freshness?
3. Why use a sync queue?
4. What is two-way extension?
5. Why review translations?
6. When should advice escalate?

## 15. Current official references
- FAO Digital Services Portfolio: https://www.fao.org/digital-services/en/
- FAO DSP publications, including offline DSP-in-a-Box material: https://www.fao.org/digital-services/resources/publications/
- FAO Digital Agricultural Extension Guide: https://www.fao.org/documents/card/en/c/cc4022en

## 16. Next step

**Previous / related:** [AGR04: Image Collection, Labelling and Expert Verification](AGR04.md)  
**Next:** [AGR-C: Consent-Aware Farm Record and Advisory Capstone](AGR-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, model guidance, troubleshooting, accessibility/offline alternatives and a 30-point rubric. Live learner/user validation remains pending.