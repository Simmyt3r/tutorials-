# AGR02: Digital Farm Records, Local-Language Labels and Offline Data Collection

**Module ID:** AGR02  
**Field / stage:** AGR · Agricultural Technology and Digital Extension  
**Prerequisites:** [AGR01](AGR01.md), [F04](F04.md) and [I11](I11.md)  
**Outcome:** Design a small offline-friendly farm record that captures only necessary data, supports local-language labels and synchronizes safely later.  
**Estimated time:** 2–3 hours plus independent practice  
**Tools/access:** Paper form, spreadsheet, offline-first form prototype or local database mock-up.  
**Safety/ethics:** Use synthetic farms. Treat exact farm location, identity and financial/production records as potentially sensitive; collect only what the workflow needs.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> A farm record is useful when the farmer can retrieve and trust it, not when the database has achieved impressive column density.

## 1. Why this matters

Farm records support memory, extension follow-up and later analysis, but rural connectivity, shared devices, literacy and privacy make offline-first and minimal-data design important.

## 2. Learning objectives

1. Choose useful farm-record fields.
2. Use stable identifiers.
3. Design local-language-friendly labels.
4. Record timestamps/status offline.
5. Separate required from optional data.
6. Plan safe synchronization and conflict handling.

## 3. Core model

~~~mermaid
flowchart LR
    Need[Need or question] --> Evidence[Gather evidence]
    Evidence --> Action[Choose a safe action]
    Action --> Check[Check result]
    Check --> Improve[Improve or escalate]
~~~

**Text alternative:** Start with a real need or question, gather relevant evidence, choose a safe action, check the result, then improve the approach or escalate when expert support is needed.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Farm record | Structured record of a farm activity/observation. |
| Offline-first | Workflow remains useful when connectivity is absent. |
| Synchronization | Reconciling local data with another store when connectivity returns. |
| Identifier | Stable value distinguishing records/entities. |
| Conflict | Two incompatible changes to the same data. |
| Data minimization | Collect only data needed for the purpose. |

## 5. Core ideas

### 1. Purposeful fields

Record crop, plot, activity, date, stage and observation only when they serve the advisory/management purpose.

### 2. Identifiers

Names alone can collide; use a simple generated farm/plot/visit ID.

### 3. Local language

Labels/audio can use the farmer's language while storing controlled underlying values for analysis.

### 4. Offline-first

Saving locally before sync protects work during network loss.

### 5. Sync conflicts

Never silently overwrite two competing observations without a rule or review.

### 6. Privacy

Exact coordinates, phone numbers and income can increase risk; make optional/approximate when the use case permits.

## 6. Guided activity: build a six-field offline visit record

1. Define a fictional extension visit purpose.
2. Choose six required fields and two optional fields.
3. Create human-readable local-language labels plus controlled internal values.
4. Add record ID and timestamp.
5. Simulate saving with no network.
6. Create a later sync-status field: pending/synced/needs-review.
7. Simulate a conflict where two users changed the same crop stage.
8. Choose a review rule rather than silent overwrite.

### Expected evidence

The record remains usable offline, minimizes personal data and surfaces synchronization conflicts.

## 7. Repeat with a different example

Build a livestock vaccination-history record using fictional data without medical dosing instructions.

## 8. Independent task: offline farm-record schema

Design a 10–12 field record for fictional crop monitoring, including multilingual labels, sync state, validation and privacy choices.

### Deliverables
- Field table.
- Required/optional rationale.
- Local-language label example.
- Offline workflow.
- Conflict rule.
- Privacy note.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Attempt or recommendation] --> Verify{Evidence sufficient?}
    Verify -->|No| More[Gather better data, source or expert input]
    More --> Verify
    Verify -->|Yes| Do[Proceed within scope]
    Do --> Result{Result acceptable?}
    Result -->|No| Escalate[Correct, document or escalate]
    Result -->|Yes| Record[Record evidence and limitations]
~~~

**Text alternative:** Do not proceed on weak evidence. Gather better data or expert input, act within scope, then correct or escalate when the result is unacceptable and document limitations even when it succeeds.

## 10. Model answer / checking guidance

A strong schema is smaller than the learner's first impulse, uses stable identifiers and records uncertainty/status explicitly.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Collect every possible field | Minimize. |
| Farmer name used as unique key | Use stable ID. |
| Local translation changes stored categories inconsistently | Separate display label from controlled value. |
| Sync silently overwrites | Flag/reconcile. |
| Offline state loses submission | Persist locally first. |

## 12. Accessibility, inclusion and offline alternatives

Use audio, icons, large controls and local language. Paper entry with later authorized digitization can be a valid fallback.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Field design | 5 |
| Identifiers/validation | 5 |
| Language labels | 5 |
| Offline flow | 5 |
| Sync/conflicts | 5 |
| Privacy | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if offline work is silently discarded, conflicts overwrite evidence without rule, or unnecessary sensitive data is mandatory.

## 14. Quick review
1. What is offline-first?
2. Why use an identifier?
3. Why separate display label from stored value?
4. What is a sync conflict?
5. Why minimize data?
6. What could pending mean?

## 15. Current official references
- FAO Digital Services Portfolio: https://www.fao.org/digital-services/en/
- FAO Principles for Socially Inclusive Digital Tools for Smallholder Farmers: https://www.fao.org/agroecology/in-action/detail/principles-for-socially-inclusive-digital-tools-for-smallholder-farmers-a-guide/en

## 16. Next step

**Previous / related:** [AGR01: Farmer Needs and Advice Boundaries](AGR01.md)  
**Next:** [AGR03: GIS, Weather and Satellite Data Awareness](AGR03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, model guidance, troubleshooting, accessibility/offline alternatives and a 30-point rubric. Live learner/user validation remains pending.