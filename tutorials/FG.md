# FG: Level 2 Practical Gate — Connect Problem Solving, Data, Design, AI and Business

**Module ID:** FG  
**Level:** L2 · Shared General Foundation Practical Gate  
**Prerequisites:** [F01](F01.md) through [F12](F12.md), or equivalent demonstrated competence  
**Assessment type:** Observed integrated practical task plus explanation  
**Estimated time:** 3–4 hours with accessibility breaks  
**Core outcome:** Propose a simple tool or service with a process, sample data and mock-up, then explain the logic, evidence, cost/value and responsible-use choices  
**Tools:** Paper and free/already-available digital tools; no paid account required  
**Data/privacy:** Synthetic data only  
**Status:** Complete written gate specification; classroom piloting and inter-rater validation pending  
**Reviewed:** 17 October 2026

> A foundation gate should test whether the ideas work together. Otherwise it is merely twelve quizzes standing on each other's shoulders wearing a capstone.

## 1. Gate purpose

FG tests integrated reasoning rather than memorized definitions. The learner receives a fictional community problem and must turn it into a small evidence-backed proposal.

## 2. Scenario

A community learning centre wants to reduce missed training sessions. Learners currently register on paper, reminders are inconsistent, attendance records are messy and staff have a small budget.

Constraints:

- low-cost or free tools;
- some learners use phones only;
- unreliable connectivity;
- no unnecessary sensitive personal data;
- staff need an offline fallback;
- the first pilot should serve 30 learners.

## 3. Required evidence stations

### Station 1: Problem and process

Write a focused problem statement, current state, desired state, constraints and a step-by-step process. Include at least one decision and one failure/recovery path.

### Station 2: Logic

Create a decision table or flowchart for reminder delivery. Example questions: Is a valid contact method available? Has the learner opted in? Has the session changed?

### Station 3: Numeracy

Given a fictional pilot budget of ₦45,000, allocate costs and calculate percentages. Use a reserve of 10% of the total ceiling inside that ceiling; distinguish this from adding 10% on top of a base cost. State which interpretation you use.

### Station 4: Data

Clean a supplied 10-row fictional registration/attendance table containing one blank, one inconsistent category and one possible duplicate. Do not invent missing data. Add a labelled chart of attendance by the supplied attendance categories, keeping an unresolved/unknown category visible.

### Station 5: Software/system model

Draw input → process → output and identify what happens locally versus through a remote service. Include a client/request/response trace, an example of structured response data and one network failure. Write pseudocode for checking each registration's consent/contact and deciding whether a reminder is eligible; trace at least three contrasting rows.

### Station 6: Design

Create a one-page reminder/registration mock-up with clear hierarchy, contrast and accessibility.

### Station 7: User evidence

Use a supplied interview note or conduct an authorized low-risk interview. Separate evidence, assumptions and one testable hypothesis.

### Station 8: AI responsibility

Review a supplied AI-generated reminder. Verify dates/facts, remove unsupported claims and explain what data should not be placed into a public AI service.

### Station 9: Business/value

Explain who benefits, what the centre spends, what success means and two risks. Compare the pilot's spending with hypothetical revenue (which may be zero); distinguish revenue, cost and surplus/deficit rather than treating allocated funding as profit.

### Station 10: Research/team communication

Use two supplied sources or approved public sources, write a 150-word evidence summary and present the proposal in three slides or an accessible equivalent.

## 4. Integrated flow

~~~mermaid
flowchart LR
    Problem[Problem evidence] --> Process[Process and logic]
    Process --> Data[Data and calculations]
    Data --> Design[Mock-up]
    Design --> Pilot[Pilot plan]
    Pilot --> Review[Evidence and review]
~~~

**Text alternative:** Evidence defines the problem, which leads to a process and logic model, data and calculations, a mock-up, a pilot plan and an evidence-based review.

## 5. Required deliverables

- Problem statement and constraints
- Process/decision diagram
- Budget calculation
- Cleaned dataset plus change log
- System diagram
- Accessible mock-up
- Evidence/assumption table
- Corrected AI-assisted text plus verification note
- Value/risk statement
- Three-slide presentation or equivalent
- Final reflection

### Worked answer: a strictly fictional pilot budget and process

For a sample ₦45,000 ceiling, a **10% reserve equals ₦4,500**, leaving ₦40,500 to allocate. One arithmetically balanced illustration is staff training ₦15,000, printed guides ₦12,000, transport ₦9,000, incidentals ₦4,500, plus reserve ₦4,500. Total = ₦45,000. Percentages of total are about 33.3%, 26.7%, 20.0%, 10.0% and 10.0%, respectively. These are dummy allocations, not a procurement estimate. A safe sample reminder process first checks consent and the current session date, sends only through an authorized channel where permitted, records any error, and maintains a paper fallback. An incomplete registration field is marked UNKNOWN rather than guessed; duplicates are investigated using a legitimate key, not blindly merged.

**Assessor note:** A learner may propose other defensible allocations if each sum and contingency is explained. Real contact permissions, accessibility and novice performance remain separate evidence gates.

### Ready-to-use synthetic assessment pack

All records, notes and sources below are invented for this gate. They are neither real participant data nor completed field research.

**Roster:** Unknown means not supplied. “Present”/“Absent” describe the fictional practice session, not the future pilot. A repeated ID is only a possible duplicate until the supplied ledger note is consulted.

| Row | Learner ID | Channel | Opted in? | Attendance |
| --- | --- | --- | --- | --- |
| R1 | L01 | Paper | Yes | Present |
| R2 | L02 | Email | Yes | Absent |
| R3 | L03 | Paper | No | Present |
| R4 | L04 | Email | Yes | present |
| R5 | L05 | UNKNOWN | Yes | Absent |
| R6 | L06 | Paper | Yes | Present |
| R7 | L07 | Email | No | Absent |
| R8 | L08 | Paper | Yes | Absent |
| R9 | L09 | Email | Yes | Present |
| R10 | L09 | Email | Yes | Present |

**Synthetic ledger note:** R9 and R10 refer to the same session/registration and R10 was entered twice accidentally. Retain raw R10 in the audit copy; exclude it from the cleaned analytical copy. Standardize lowercase present to Present. Do not invent L05's contact channel. After confirmed de-duplication there are **9 records: 5 Present and 4 Absent**, with **1 unknown channel**. State that this small fictional pack is not evidence about all 30 future pilot learners.

**Interview card U1, fictional learner:** “I check the paper notice when I come to class. I do not want personal phone details collected for this practice. A clearly labelled session date would help me.”

**Interview card U2, fictional tutor:** “I can update one master session sheet. I cannot guarantee instant messages when the network is unavailable.”

**Source S1, invented practice service log, 1 December 2026:** Of 12 simulated online reminder attempts, 3 timed out without a recorded receipt. No attendance effect was measured.

**Source S2, invented class feedback summary, 2 December 2026:** Of 8 fictional respondents, 5 requested a visible date/time notice. The respondents were not linked to the service-log attempts.

For Station 10, cite S1/S2 as synthetic pack items with their dates. Compare attempts with respondents; do not combine their denominators. A 150-word summary may conclude that a visible fallback merits testing, not that reminders already improved attendance.

**Authoritative fictional session brief:** Community Practice Session; 12 December 2026; 10:00 AM; Practice Room B; no fee; bring a notebook; no certificate promised.

**Simulated AI reminder to repair:** “Community Practice Session is on 13 December at noon in Room C. Pay ₦2,000 to receive a guaranteed professional certificate. Send a photo of your ID.”

**Expected correction:** Restore the date, time and room from the brief; remove the fee, certificate promise and ID request. Record unsupported claims individually. Do not upload any real roster or contact details to an AI service.

### Assessor logic and system checking guide

A defensible reminder rule is: if consent is not Yes, do not send; if the channel is unknown, flag clarification; otherwise prepare the approved channel's reminder using the current session brief. This is preparation logic, not proof that a message was delivered.

~~~text
FOR EACH record IN cleaned_roster
    IF record.opted_in != YES
        decision = NO_REMINDER
    ELSE IF record.channel = UNKNOWN
        decision = NEEDS_CLARIFICATION
    ELSE
        decision = PREPARE_APPROVED_CHANNEL
    END IF
    RECORD record.id, decision
END FOR
~~~

**Trace checks:** L03 → no reminder; L05 → clarification; L02 → prepare Email; L01 → prepare Paper. None should be recorded as “delivered” without actual evidence. A system model can show the local draft/queue and a separately authorized remote service receiving a request and returning an accepted/error status. A timeout leaves delivery uncertain; it does not authorize endless duplicate retries.

**Budget interpretation:** At a 45000 ceiling, reserve 4500 and allocate 40500. If the class is free and no other revenue is included in the model, revenue is 0 and modeled cost consumes funding; calling the entire grant “profit” is incorrect. State how your proposal is financed and which costs are omitted.

## 6. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| F01 problem decomposition | 8 |
| F02 logic and decisions | 8 |
| F03 numeracy | 8 |
| F04 data literacy | 8 |
| F05 software model | 8 |
| F06 internet/API awareness | 8 |
| F07 programming logic | 8 |
| F08 visual communication | 8 |
| F09 user/customer evidence | 8 |
| F10 AI responsibility | 8 |
| F11 business fundamentals | 8 |
| F12 research/team communication | 8 |
| Integration and explanation | 4 |
| **Total** | **100** |

**Suggested gate:** 75/100 overall, at least 5/8 in every F01–F12 row, and all critical conditions passed.

**Map evidence before scoring:** Station 5 must supply both the F06 request/response explanation and the F07 pseudocode/trace, rather than scoring those rows from an unrelated diagram. Station 4 supplies the chart checked by the data-literacy critical condition. Station 9 must include the cost/revenue distinction checked in F11.

For each 8-point row, use: **7–8** accurate independent application with verification; **5–6** mostly correct application with minor omissions; **3–4** partial understanding requiring meaningful skill prompts; **1–2** fragmentary supported evidence; **0** no evidence. Record exact help and which action it supplied. Accessibility setup and reading instructions aloud are not substitutions for reasoning.

Do not mark an unattempted row as passed based on the overall total. A paper trace can establish this gate's conceptual reasoning, while any digital-tool execution claim needs its own actual observation. Preserve that distinction in the result record.

## 7. Critical conditions

Automatic remediation is required if the learner:

- invents missing data and presents it as observed;
- exposes real sensitive information in the exercise;
- treats AI output as verified evidence without checking;
- cannot explain their process or decision logic;
- creates a misleading chart intentionally or cannot interpret it;
- confuses revenue with profit after remediation;
- cannot identify the user/problem their proposal addresses.

## 8. Remediation map

| Weak evidence | Return to |
| --- | --- |
| Problem/process | F01 |
| Conditions/loops | F02/F07 |
| Percentages/units | F03 |
| Cleaning/charts | F04 |
| Software layers | F05 |
| Web/API trace | F06 |
| Visual clarity | F08 |
| User evidence | F09 |
| AI verification | F10 |
| Economics | F11 |
| Sources/teamwork | F12 |

## 9. Accessibility

Allow screen readers, voice input, large print, local-language explanation, alternative input devices and extra time. The same competence may be demonstrated with equivalent accessible artifacts.

Paper simulation can support conceptual evidence, but live digital competence should only be claimed for tasks actually demonstrated on a device.

## 10. Assessor checklist

- [ ] Learner explains the problem without prompting.
- [ ] Process contains sequence, decision and recovery.
- [ ] Calculations are checked.
- [ ] Data cleaning is documented.
- [ ] Diagram distinguishes user/app/data or client/server where relevant.
- [ ] Mock-up is readable and accessible.
- [ ] Evidence is separated from assumptions.
- [ ] AI claims are verified.
- [ ] Costs/value/risks are explained.
- [ ] Sources are identifiable.
- [ ] Learner can answer why each design choice exists.
- [ ] F06 and F07 each have separately identifiable trace evidence.
- [ ] Every 8-point row has evidence, score, assistance notes and a remediation action if below 5.
- [ ] Synthetic cards, assumptions and actual observations are labelled distinctly.

### Fresh reattempt without memorizing the pack

Keep the same station requirements but replace the session brief with **Reading Practice, 19 December 2026, 2:00 PM, Practice Room C**. Ask the learner to inspect a new reminder containing the old room/time and an invented prize. Change the budget ceiling to **50000**: a 10% internal reserve is **5000**, leaving **45000** to allocate. Use a newly permuted synthetic roster with one unknown channel and one ledger-confirmed duplicate; score the cleaning method, not memory of row numbers.

This reattempt is a proposed variant with comparable tasks, not a validated parallel examination.

## 11. Final reflection questions

1. Which assumption is most likely to be wrong?
2. What would you test first with five learners?
3. What would make you stop or redesign the pilot?
4. Which data should not be collected?
5. Which specialization would you like to sample next and why?

## 12. Next stage

**Previous:** [F12: Research, Communication and Teamwork](F12.md)  
**Next authored:** [E01: Web Development Sampler](E01.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written Level 2 practical gate with ten integrated stations, a 100-point rubric, critical conditions, remediation mapping and accessibility rules. Classroom piloting and inter-rater validation remain pending.