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

Given a fictional pilot budget of ₦45,000, allocate costs and calculate percentages. Include one 10 percent contingency scenario.

### Station 4: Data

Clean a supplied 10-row fictional registration/attendance table containing one blank, one inconsistent category and one possible duplicate. Do not invent missing data.

### Station 5: Software/system model

Draw input → process → output and identify what happens locally versus through a remote service.

### Station 6: Design

Create a one-page reminder/registration mock-up with clear hierarchy, contrast and accessibility.

### Station 7: User evidence

Use a supplied interview note or conduct an authorized low-risk interview. Separate evidence, assumptions and one testable hypothesis.

### Station 8: AI responsibility

Review a supplied AI-generated reminder. Verify dates/facts, remove unsupported claims and explain what data should not be placed into a public AI service.

### Station 9: Business/value

Explain who benefits, what the centre spends, what success means and two risks.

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