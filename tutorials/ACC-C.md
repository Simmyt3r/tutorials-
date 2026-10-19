# ACC-C: Accessibility Repair Capstone — Audit, Repair and Publish Before/After Evidence

**Module ID:** ACC-C  
**Field:** ACC · Digital Accessibility and Assistive Technology  
**Prerequisites:** ACC01–ACC05. ACC05 remains a required prerequisite even if this capstone specification is authored earlier in the repository.  
**Assessment type:** Practical accessibility audit and repair using synthetic or authorized content  
**Estimated time:** 4–6 hours  
**Outcome:** Audit a deliberately inaccessible page or document, repair major barriers, retest manually and with available tools, and publish a before/after evidence package with limitations  
**Tools:** Browser/document editor, keyboard, available accessibility checker, and at least one assistive-technology observation route  
**Safety/privacy:** Use local, tutor-provided or explicitly authorized content. Do not publish private user data or claim conformance from automated testing alone.  
**Status:** Complete written capstone specification; ACC05 and live user-validation evidence remain pending prerequisites  
**Reviewed:** 19 October 2026

> Accessibility repair is not adding an alt attribute to one image and declaring civilization saved.

## 1. Capstone purpose

ACC-C tests whether the learner can find, prioritize, repair and re-test accessibility barriers using multiple evidence sources.

The capstone is deliberately built around before/after evidence because accessibility claims should be inspectable.

## 2. Practice artifact

Use a tutor-provided or authorized page/document containing several intentional barriers, such as:

- poor heading structure;
- missing or unhelpful alt text;
- low text contrast;
- color-only status indicators;
- missing captions/transcript;
- keyboard-inaccessible control;
- confusing focus order;
- hidden/weak focus indicator;
- unlabeled form field;
- vague error message;
- unclear link text;
- poor zoom/reflow behavior.

## 3. Baseline audit

Before changing anything:

1. Save a baseline copy.
2. Record tool/browser/version where relevant.
3. Test headings/structure.
4. Test keyboard-only operation.
5. Check visible focus.
6. Check form labels/instructions/errors.
7. Check meaningful images.
8. Check captions/transcripts.
9. Check contrast and color-only meaning.
10. Check zoom/magnification.
11. Run an automated checker if available.
12. Record what automation cannot determine.

## 4. Prioritize findings

Classify each finding by:

- task impact;
- frequency/scope;
- whether the user can recover;
- severity of exclusion;
- effort/dependency.

Do not treat automated issue count as severity ranking.

## 5. Repair cycle

~~~mermaid
flowchart LR
    Baseline[Baseline audit] --> Prioritize[Prioritize barriers]
    Prioritize --> Repair[Repair structure interaction and content]
    Repair --> Retest[Manual and tool retest]
    Retest --> Compare[Compare before and after]
    Compare --> Limit[Document remaining limits]
~~~

**Text alternative:** Audit the baseline, prioritize barriers, repair the page or document, retest manually and with tools, compare before/after evidence and document remaining limitations.

## 6. Required repair areas

The final artifact should include evidence from at least five categories:

- structure/readability;
- image/media alternatives;
- keyboard/focus;
- forms/errors;
- contrast/color;
- zoom/reflow or assistive-technology interaction.

## 7. Automated checks are evidence, not verdicts

Automated tools can identify some machine-detectable problems. They cannot determine every contextual question, such as whether alt text conveys the image's real purpose or whether a workflow makes sense to users.

Record:

- automated findings;
- manual findings;
- findings requiring human judgement;
- findings requiring user feedback.

## 8. Assistive-technology observation

Use at least one available route:

- screen-reader demonstration;
- magnification/zoom;
- speech input;
- switch/keyboard-equivalent navigation;
- tutor-provided recorded AT walkthrough if live access is unavailable.

State the limits of the demonstration. One tool/session does not represent all disabled users.

## 9. User feedback

When ethical, available and consented, include feedback from a disabled user or accessibility reviewer.

If no real-user feedback is available:

- do not invent it;
- state that validation is pending;
- separate standards/manual evidence from user evidence.

## 10. Before/after evidence package

Required:

- baseline artifact or screenshots/descriptions;
- issue register;
- priority rationale;
- repaired artifact;
- changed-code/content excerpts where relevant;
- keyboard/focus retest;
- content/contrast/media retest;
- automated report before/after where available;
- assistive-technology observation;
- unresolved limitations;
- user-validation status.

## 11. Verification flow

~~~mermaid
flowchart TD
    Fix[Repair] --> Manual[Manual check]
    Manual --> Auto[Automated check where useful]
    Auto --> AT[Assistive-technology observation]
    AT --> User{Real-user feedback available?}
    User -->|Yes| Feedback[Record consented feedback and revise]
    User -->|No| Pending[State user validation pending]
    Feedback --> Final[Publish evidence and limitations]
    Pending --> Final
~~~

**Text alternative:** After repair, perform manual and automated checks, observe assistive-technology behavior, include real-user feedback when available or clearly state it is pending, then publish the evidence and limitations.

## 12. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| Baseline audit quality | 15 |
| Prioritization | 10 |
| Content/structure repair | 15 |
| Keyboard/focus/forms repair | 15 |
| Media/contrast/zoom repair | 15 |
| Automated/manual evidence distinction | 10 |
| Assistive-technology observation | 10 |
| Before/after documentation and limitations | 10 |
| **Total** | **100** |

**Suggested mastery:** 75/100, with no critical condition failed.

## 13. Critical conditions

Do not pass if the learner:

- claims full accessibility solely from an automated checker;
- leaves the core task unusable by keyboard and dismisses it;
- removes or obscures visible focus without equivalent accessible behavior;
- uses stereotypes instead of evidence;
- fabricates disabled-user feedback;
- publishes private user data;
- treats one assistive-technology demo as universal proof.

## 14. Current official references

- WCAG 2.2 Recommendation: https://www.w3.org/TR/WCAG22/
- W3C WAI What's New in WCAG 2.2: https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
- W3C WAI Developing for Accessibility: https://www.w3.org/WAI/tips/developing/
- WAI-ARIA Overview: https://www.w3.org/WAI/standards-guidelines/aria/

## 15. Completion

**Previous required module:** **ACC05: Manual Checks, Automated Reports and Real-User Feedback** (planned at the time this capstone specification was authored)  
**Next:** Track completion / related UX, web, testing or assistive-technology practice  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written accessibility capstone specification with before/after audit evidence, manual and automated checks, assistive-technology observation, a 100-point rubric and explicit limits on conformance claims. ACC05 and live user-validation evidence remain pending prerequisites.