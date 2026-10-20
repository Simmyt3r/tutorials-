# AGR-C: Agricultural Technology Capstone — Consent-Aware Farm Record and Advisory Workflow

**Module ID:** AGR-C  
**Field:** AGR · Agricultural Technology and Digital Extension  
**Prerequisites:** AGR01–AGR05  
**Assessment type:** Practical prototype plus expert-review and farmer-feedback evidence  
**Estimated time:** 4–6 hours  
**Outcome:** Prototype a consent-aware offline farm-record/advisory workflow using synthetic data, uncertainty labels, human extension review and accessible feedback routes  
**Tools:** Paper/mobile prototype, spreadsheet/local database mock-up, optional mapping/image components; no production deployment required  
**Safety:** Do not diagnose or prescribe real agricultural/veterinary treatment from the capstone. Use synthetic or fully authorized data. Expert review must be clearly identified.  
**Status:** Complete written capstone specification; field, extension-officer and farmer validation remain pending  
**Reviewed:** 19 October 2026

> The capstone succeeds when it helps a farmer make a safer, better-informed next decision. It does not succeed merely because it contains AI, maps and enough icons to alarm a grant reviewer.

## 1. Capstone brief

Design a prototype for one narrow agricultural extension workflow, such as:

- crop observation and extension referral;
- planting/activity record with crop-calendar reminders;
- livestock observation and officer referral;
- offline farm visit record;
- weather/satellite evidence summary with field validation;
- image-assisted identification suggestion with expert verification.

## 2. Mandatory user context

Define:

- intended farmer/user group;
- language/literacy assumptions;
- connectivity/device constraints;
- agricultural decision being supported;
- expert/extension role;
- data that is genuinely necessary.

## 3. Consent and data minimization

Before recording optional identity, media or location:

- explain the purpose;
- distinguish required from optional;
- use fictional/approximate values for assessment;
- provide a route to correct/remove locally stored practice data;
- document who can access synced records.

## 4. Offline-first record flow

~~~mermaid
flowchart LR
    Farmer[Farmer or field officer] --> Local[Local offline record]
    Local --> Guidance[Approved guidance or suggestion]
    Guidance --> Review{Needs expert review?}
    Review -->|Yes| Officer[Extension or qualified expert]
    Review -->|No| Feedback[Farmer feedback]
    Officer --> Feedback
    Feedback --> Sync[Safe later synchronization]
~~~

**Text alternative:** The farmer or field officer creates an offline record, receives approved guidance or a bounded suggestion, uncertain/high-impact cases go to an extension expert, feedback is collected, and records synchronize safely later.

## 5. Required technical/interaction evidence

The prototype must demonstrate:

- stable record IDs;
- offline save;
- sync state;
- conflict or duplicate handling;
- content version/freshness;
- local-language or accessible route;
- feedback mechanism;
- expert escalation;
- uncertainty/needs-review state.

## 6. Evidence modules

### A. Farmer need and boundaries

Use AGR01 to show the farmer's actual question and what the software will not decide.

### B. Farm records

Use AGR02 to show minimal fields, identifiers, local-language labels and offline sync.

### C. Geospatial/weather/satellite evidence

If included, use AGR03 rules: quality flags, cloud/forecast uncertainty and ground validation. Do not convert NDVI directly into diagnosis.

### D. Image workflow

If included, use AGR04 rules: consent/provenance, quality metadata, needs-review labels and expert correction history.

### E. Delivery and feedback

Use AGR05 to show offline availability, freshness and two-way feedback.

## 7. Advisory safety decision

~~~mermaid
flowchart TD
    Observation[Observation or farmer question] --> Evidence{Enough approved evidence?}
    Evidence -->|No| Refer[Refer to extension expert]
    Evidence -->|Yes| Impact{High-impact diagnosis or treatment?}
    Impact -->|Yes| Refer
    Impact -->|No| Guidance[Give bounded approved guidance]
    Guidance --> Feedback[Ask for outcome or correction]
    Refer --> Feedback
~~~

**Text alternative:** If evidence is insufficient or the request involves high-impact diagnosis/treatment, refer to a qualified extension expert. Otherwise provide bounded approved guidance and collect feedback.

## 8. Required deliverables

- User/context profile
- Consent/data-minimization note
- Farm-record schema
- Offline/sync workflow
- Advisory content ownership/freshness rule
- Expert escalation rule
- Map/weather/satellite limitation note if used
- Image dataset/review note if used
- Farmer feedback route
- Prototype screens/cards
- Five test cases including offline and uncertain case
- Limitations and validation status

## 9. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| Farmer need and responsible boundary | 15 |
| Data minimization, consent and records | 15 |
| Offline/sync reliability | 15 |
| Agricultural evidence and uncertainty | 15 |
| Expert review/escalation | 15 |
| Accessibility, language and feedback | 15 |
| Testing and limitations | 10 |
| **Total** | **100** |

**Suggested mastery:** 75/100 with all critical conditions passed.

## 10. Critical conditions

Do not pass if the learner:

- gives unsupported pesticide, veterinary drug, dosage or diagnosis advice;
- treats satellite/NDVI output as certain ground truth;
- fabricates extension-officer or farmer validation;
- silently loses offline records or overwrites conflicting evidence;
- requires unnecessary sensitive data;
- hides stale advisory content;
- removes expert escalation from a high-impact workflow.

## 11. Validation status

This capstone can be completed as a prototype with synthetic data, but production-readiness must not be claimed until the relevant content has been reviewed by qualified agricultural professionals and the workflow has been tested with intended users.

## 12. Official references

- FAO Extension and Advisory Services: https://www.fao.org/research-extension-systems/extension-and-advisory-services/
- FAO Digital Services Portfolio: https://www.fao.org/digital-services/en/
- FAO Digital Agricultural Extension Guide: https://www.fao.org/documents/card/en/c/cc4022en
- FAO Principles for Socially Inclusive Digital Tools: https://www.fao.org/agroecology/in-action/detail/principles-for-socially-inclusive-digital-tools-for-smallholder-farmers-a-guide/en

## 13. Completion

**Previous:** [AGR05: Offline-First Mobile Delivery and Farmer Feedback](AGR05.md)  
**Next:** Related GIS, data, AI, mobile or agriculture software-practice nodes  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written agricultural-technology capstone with offline records, consent, uncertainty, expert review, feedback, a 100-point rubric and explicit production-validation limits. Live field validation remains pending.

## 14. Worked answer: a fictional offline crop-observation referral

**This is a synthetic data and safety example, not a real agronomic recommendation.** A crop-extension learner creates a note labelled FARM-DEMO-01 with crop Maize, observation Some leaves show discoloration, date 20 October 2026, location withheld, photo not required, consent for local record Yes, consent for later sharing Pending.

**Expected workflow:** Local record starts as UNSYNCED; a second visit adds an observation; the device cannot connect to the network; both versions remain available offline with unique record identifiers and a visible pending-sync indicator. Because a leaf symptom alone cannot establish a cause, the app displays Diagnosis not established; please consult a qualified extension officer. The learner does not prescribe pesticides, dosages, veterinary medicines or treatment.

**Expected test and model response:**

| Case | Responsible expected result | Actual evidence |
| --- | --- | --- |
| No network | Save locally with UNSYNCED status | NOT RUN |
| Duplicate retry | Do not silently duplicate visit | NOT RUN |
| Missing photo | Allow textual observation if photo optional | NOT RUN |
| Conflicting updates | Preserve both and request human resolution | NOT RUN |
| Unknown condition | Refer to qualified officer; show uncertainty | NOT RUN |

**Independent variation:** The user withdraws consent to share a photograph before sync. The model response blocks upload of that optional media, preserves the permitted local record under the applicable deletion/retention policy, and records a privacy-safe audit reason. A field pilot must be reviewed by appropriate agricultural specialists and intended users before any production claims.
