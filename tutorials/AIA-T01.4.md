# AIA-T01.4: Add Context, Constraints and an Exact Output Format

**Module ID:** AIA-T01.4  
**Track:** AI Literacy and Applied AI · micro-lesson  
**Prerequisites:** [AIA-T01](AIA-T01.md), [previous](AIA-T01.3.md)  
**Duration:** 45–90 minutes  
**Outcome:** Improve a prompt systematically while protecting personal data and checking the resulting structure.  
**Access:** Authorized ChatGPT or equivalent where available; instructor-led print simulation otherwise.  
**Status:** Authored; any live assistant and learner tests require an actual observed attempt.  
**Safeguard:** No passwords, OTPs, NINs, client documents or unapproved personally identifying details in prompts.

## 1. Small learning problem

An assistant can explain and quiz, but the learner must judge accuracy and independently complete the underlying skill. This micro-lesson teaches one safe step and its limits; it does not promise that an AI output is true or current.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Basic prompt]-->B[Add situation]
 B-->C[Set limits]
 C-->D[Specify output]
 D-->E[Review and correct]
~~~

**Text alternative:** Select a low-risk task, write a clear request, evaluate the response critically, check independent evidence and record what is not known.

## 3. Vocabulary

**Context:** relevant background. **Constraint:** requirement or boundary. **Output format:** table, checklist, paragraphs, JSON etc. **Over-specification:** too many rigid rules that defeat the learning purpose.

## 4. Guided practice from zero

1. Start with `Explain cloud storage`. A beginner may need to know what it is and what happens offline; plan the exact learning task first.
2. Add **fictional** context: `A class uses low-data Android phones, has no paid cloud subscription and stores short practice notes.` Do not paste a real student's device identifiers.
3. Add constraints: `Use plain English; define every technical term; never request an account or subscription.`
4. Add output: `Give (1) three differences between local and cloud storage, (2) one text diagram, (3) a two-question quiz with answers after the questions.`
5. Write the complete revised prompt in a notebook, then submit to approved chat if available or give it to another learner for peer review.
6. Examine response structure: exactly three differences, understandable text diagram and two questions. The model may not always follow instructions; correct explicitly.
7. Independently verify claims: offline files can remain available locally; cloud sync needs network at some point; privacy depends on service controls. Avoid blanket claims that cloud is always insecure.
8. Change one constraint at a time (e.g., audience from adult to 10-year-old) and explain why words/examples should change but facts must remain accurate.
9. Record what actually happened or NOT RUN, one correction and the final safe reusable prompt.

## 5. Instructor-led change

A prompt asks both `under 50 words` and `write 10 detailed steps`. Explain the conflict and remove one constraint to protect clarity.

## 6. Independent task

Draft a structured prompt about checking whether a file is backed up, with a three-column table and two warnings; compare against unstructured prompt without claiming any response not observed.

**Deliverables:** Exact safe prompt text, expected output and the actual response only if observed, independent attempt, validation links or device evidence, misconception correction, privacy check and PASS/FAIL/NOT RUN for every unexecuted step.

## 7. Worked solution

Clear context is only what materially improves the answer; output formatting makes verification easier, but does not make claims true.

## 8. Common problems and safe remedies

Model ignores format: ask it to revise and manually check. Repetitive sections: reduce constraints. Upload suggested: use fictional data instead.

## 9. Review questions and answers

1. Is an AI-generated explanation automatically a verified fact? **No.**
2. Must learners supply a password or identity number? **No.**
3. Does a source link alone prove a claim? **No; the source must support it.**
4. Is getting a hint the same as completing a task independently? **No.**
5. What does NOT RUN mean? **The tool/action was not actually used or observed.**

## 10. Mastery rubric (30 points)

| Criterion | Marks |
| --- | ---: |
| Bounded beginner-safe question | 5 |
| Clear and ethical prompt | 5 |
| Independent skill attempt | 5 |
| Real source-based verification | 5 |
| Correct uncertainty, errors and privacy | 5 |
| Actual evidence, access note and explanation | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30 with no unsafe data sharing, plus actual independent tool practice for a tool-proficiency badge.

## 11. No-device/offline path

An instructor may supply a **clearly fictional, already printed** assistant dialogue. Learners write their own prompt and compare claims to legitimate printed references. This evaluates critical reasoning only; it must not be called live AI proficiency.

## 12. References and progression

**Next:** [AIA-T01.5](AIA-T01.5.md)  
**Parent:** [AIA-T01](AIA-T01.md)  
**Official product documentation:** https://help.openai.com/en/articles/11780217-study-mode  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)

**Editorial note:** Platform controls can vary across account types, supported interfaces and updates; menu paths should be checked at the moment of instruction.
