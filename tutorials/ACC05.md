# ACC05: Manual Checks, Automated Reports and Real-User Feedback

**Module ID:** ACC05  
**Field / stage:** ACC · Digital Accessibility and Assistive Technology  
**Prerequisites:** [ACC01](ACC01.md) through [ACC04](ACC04.md)  
**Outcome:** Combine manual accessibility checks, an automated report and an assistive-technology or real-user observation without treating any single method as a complete verdict.  
**Estimated time:** 2–3 hours plus independent practice  
**Tools/access:** Tutor-provided page/document, keyboard, browser, an available accessibility checker, and an assistive-technology observation route.  
**Safety/ethics:** Test only authorized content. Do not collect disability or personal information unnecessarily. Never invent user feedback.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> An accessibility score is a clue. It is not a tiny electronic certificate declaring every human can now use the product.

## 1. Why this matters

Accessibility evaluation needs complementary methods. Automated tools can identify some rule-based issues; manual inspection reveals contextual and interaction problems; assistive-technology and disabled-user feedback can expose barriers neither method predicts.

## 2. Learning objectives

1. Explain strengths and limits of automated checks.
2. Run a structured manual check.
3. Interpret automated findings without worshipping the score.
4. Separate tool findings from human judgement.
5. Observe assistive-technology/user feedback appropriately.
6. Prioritize findings and record limitations.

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
| Automated check | Software-based test of machine-detectable accessibility conditions. |
| Manual check | Human inspection or interaction test. |
| False positive | Tool reports a problem that is not actually a failure in context. |
| False negative | A real barrier is not reported by the tool. |
| User feedback | Evidence from people attempting real tasks. |
| Conformance claim | Statement that content meets specified accessibility requirements. |

## 5. Core ideas

### 1. Automation is partial

W3C explicitly presents evaluation tools as aids; different tools support automated, manual and simulated-user evaluation. Tools cannot determine every accessibility question.

### 2. Manual checks

Keyboard operation, focus order, meaningful alt text, understandable errors and reading order often need human judgement.

### 3. Assistive-technology observation

AT demonstrations reveal interaction issues but one tool/configuration is not representative of all users.

### 4. Disabled-user feedback

Real users can expose task barriers and workarounds that checklists miss. Participation must be consented and compensated/fair where appropriate.

### 5. Prioritization

Rank by user impact, task blockage, scope and confidence in the finding rather than raw issue count.

### 6. Evidence language

State tested scope, tools, versions and unresolved areas. Avoid claiming fully accessible from a limited audit.

## 6. Guided activity: three-method audit of a practice form

1. Save a baseline copy of the tutor-provided form.
2. Run one available automated checker and export or record findings.
3. Manually test headings, labels, keyboard use, focus, contrast and errors.
4. Perform one assistive-technology observation or use an approved recorded walkthrough.
5. Classify each finding as automated, manual, AT/user, or overlapping.
6. Remove duplicates and investigate disagreements.
7. Rank the top five barriers by task impact.
8. Write one paragraph describing what the audit does not prove.

### Expected evidence

The audit distinguishes evidence sources, does not equate tool score with accessibility and gives a defensible priority list.

## 7. Repeat with a different example

Audit a short document or navigation menu using the same evidence categories.

## 8. Independent task: mixed-method accessibility review

Audit an authorized small page/document using at least two evaluation methods plus an AT/user-observation route where available. Produce an issue register and limitations note.

### Deliverables
- Scope/tool/version record.
- Automated results.
- Manual checklist.
- AT/user-observation note.
- Prioritized issue register.
- Limitations/conformance-language note.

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

A strong report may disagree with the automated tool, but explains why using observable task/standard evidence. It never fabricates user testing.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Tool score = conformance | Use mixed methods. |
| Every automated flag accepted blindly | Inspect context. |
| No manual keyboard test | Include it. |
| One screen-reader run = all users | State limits. |
| User feedback invented because no participant available | Mark validation pending. |

## 12. Accessibility, inclusion and offline alternatives

The evaluation process itself must be accessible. Learners may use their own assistive technology; disabled participants are not required to serve as unpaid universal representatives.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Automated-tool interpretation | 5 |
| Manual checks | 5 |
| AT/user observation | 5 |
| Issue triage | 5 |
| Evidence/limitations | 5 |
| Independent review | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner claims full accessibility from automation alone, fabricates user feedback or ignores a core task blocker after it is observed.

## 14. Quick review
1. What can automation do well?
2. What is a false negative?
3. Why run manual checks?
4. Does one AT demonstration represent all users?
5. How should issues be prioritized?
6. What should a limitations note contain?

## 15. Current official references
- W3C WAI Evaluating Web Accessibility Overview: https://www.w3.org/WAI/test-evaluate/
- W3C WAI Evaluation Tools Overview: https://www.w3.org/WAI/test-evaluate/tools/
- W3C WAI Selecting Evaluation Tools: https://www.w3.org/WAI/test-evaluate/tools/selecting/

## 16. Next step

**Previous / related:** [ACC04: Screen Readers, Magnification, Speech Input and Assistive Technologies](ACC04.md)  
**Next:** [ACC-C: Accessibility Repair Capstone](ACC-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, model guidance, troubleshooting, accessibility/offline alternatives and a 30-point rubric. Live learner/user validation remains pending.