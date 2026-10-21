# AIA-T01.5: Use an Assistant to Generate Practice, Then Solve It Yourself

**Module ID:** AIA-T01.5  
**Track:** AI Literacy and Applied AI · micro-lesson  
**Prerequisites:** [AIA-T01](AIA-T01.md), [previous](AIA-T01.4.md)  
**Duration:** 45–90 minutes  
**Outcome:** Obtain one safe practice quiz, attempt independently, then use feedback without copying the answer.  
**Access:** Authorized ChatGPT or equivalent where available; instructor-led print simulation otherwise.  
**Status:** Authored; any live assistant and learner tests require an actual observed attempt.  
**Safeguard:** No passwords, OTPs, NINs, client documents or unapproved personally identifying details in prompts.

## 1. Small learning problem

An assistant can explain and quiz, but the learner must judge accuracy and independently complete the underlying skill. This micro-lesson teaches one safe step and its limits; it does not promise that an AI output is true or current.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Choose topic]-->B[Ask assistant for hints]
 B-->C[Hide solution]
 C-->D[Solve alone]
 D-->E[Compare with correct method]
 E-->F[Explain error]
~~~

**Text alternative:** Select a low-risk task, write a clear request, evaluate the response critically, check independent evidence and record what is not known.

## 3. Vocabulary

**Active recall:** try to remember without answer. **Worked solution:** method shown after attempt. **Hint:** clue rather than final response. **Mastery:** demonstrated independent skill, not a pleasant conversation.

## 4. Guided practice from zero

1. Select prior spreadsheet concept: rows and columns. Decide three questions: identify B3; explain why formula `=B2*C2` changes if B2 changes; calculate 3×200.
2. Prepare prompt `Give three questions about spreadsheet cells/formulas. Ask one at a time. Do not reveal answers until I attempt each. Then explain mistakes with a hint and a worked solution.`
3. Write predicted answers in a closed notebook: B3 is column B row 3; referenced multiplication recalculates; 3×200=600.
4. If live assistant available, attempt without pasting the predicted answers. If unavailable, instructor reads questions and keeps model answers out of view until the attempt.
5. Answer each question independently. Record whether hints were needed, and do not call an assisted answer independently mastered.
6. Review any AI solution against actual spreadsheet results or manual calculation. Correct a plausible wrong answer: `=B2*C2` is multiplication, not addition.
7. Create a new exercise: `=4*150` → 600; use fresh data to demonstrate transfer rather than memorizing one example.
8. Document number independently correct, hints given, error category, repair and next step. A chatbot's encouragement is not an assessment credential.
9. Reflect on when using an assistant too early could stop a learner from learning a skill.

## 5. Instructor-led change

Teacher asks why 2 items at ₦300 cost ₦600. Learner must show 2×300, not merely accept a chatbot answer.

## 6. Independent task

Design a five-question quiz for a new basic ICT topic, attempt it without AI answers, review one wrong answer using a source and write a second harder quiz.

**Deliverables:** Exact safe prompt text, expected output and the actual response only if observed, independent attempt, validation links or device evidence, misconception correction, privacy check and PASS/FAIL/NOT RUN for every unexecuted step.

## 7. Worked solution

Spreadsheet: B3 = col B row3; 3×200=600; changed inputs recalculate formula if input values are correctly typed. Independent evidence separate from hints.

## 8. Common problems and safe remedies

Assistant reveals solution prematurely: restart with hint-only instruction and still do original unaided attempt. Hallucinated grading: human/source verification.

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

**Next:** [AIA-T01.6](AIA-T01.6.md)  
**Parent:** [AIA-T01](AIA-T01.md)  
**Official product documentation:** https://help.openai.com/en/articles/11780217-study-mode  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)

**Editorial note:** Platform controls can vary across account types, supported interfaces and updates; menu paths should be checked at the moment of instruction.
