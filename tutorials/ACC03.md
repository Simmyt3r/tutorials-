# ACC03: Keyboard Navigation, Focus Order, Accessible Forms and Error Messages

**Module ID:** ACC03  
**Stage / field:** ACC · Digital Accessibility and Assistive Technology  
**Prerequisites:** [ACC02](ACC02.md), [E01](E01.md) or equivalent basic web/document interaction  
**Outcome:** Test a small interface without a mouse and repair focus, labels, instructions and errors so the task can be completed by keyboard.  
**Estimated time:** 60–120 minutes plus independent practice  
**Tools/access:** Browser and simple tutor-provided page/form or paper interaction map.  
**Safety/ethics:** Test only local/tutor-provided/authorized content. Do not submit real sensitive data.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> If a button works only for a mouse, it is less a button and more a suggestion to some users.

## 1. Why this matters

Many people navigate with keyboards, switches or other keyboard-compatible input. Forms also need programmatic labels, understandable instructions and recoverable errors.

## 2. Learning objectives

1. Navigate interactively by keyboard.
2. Track focus order.
3. Check visible focus.
4. Identify keyboard traps.
5. Associate labels/instructions with controls.
6. Write specific error messages.

## 3. Core model

~~~mermaid
flowchart LR
    A[Need or situation] --> B[Understand people and constraints]
    B --> C[Choose an approach]
    C --> D[Build, communicate or support]
    D --> E[Test with evidence]
    E --> F[Improve]
~~~

**Text alternative:** Start from a need or situation, understand the people and constraints, choose an approach, build or communicate, test it with evidence, then improve it.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Keyboard focus | Current interactive element receiving keyboard actions. |
| Focus order | Sequence focus follows through controls. |
| Focus indicator | Visible cue showing the focused element. |
| Keyboard trap | Situation where focus cannot move away normally. |
| Label | Text identifying a form control. |
| Error identification | Message showing where/what went wrong. |

## 5. Core ideas

### 1. Keyboard operation

Interactive functionality should be operable without requiring a mouse where accessibility requirements apply.

### 2. Logical focus order

Focus should generally follow a meaningful sequence.

### 3. Visible focus

Users need to know which control is active; WCAG 2.2 includes requirements related to focus visibility/obscuring.

### 4. No traps

Users must be able to navigate into and out of controls using expected mechanisms.

### 5. Labels/instructions

Placeholder text alone is often insufficient as a durable label.

### 6. Errors

Say which field has the problem, what is wrong and how to correct it where possible.

## 6. Guided activity: keyboard-test a fictional registration form

1. Start at the browser/page beginning.
2. Use Tab/Shift+Tab without a mouse.
3. Record focus order.
4. Identify any skipped or trapped control.
5. Check whether focus is visible and not hidden.
6. Check every field has a meaningful label.
7. Submit intentionally invalid synthetic data.
8. Rewrite vague errors such as Invalid input into specific correction guidance.

### Expected evidence

The form can be navigated in a logical order with visible focus and errors that identify the problem and recovery.

## 7. Repeat with a different scenario

Test a menu/dialog or another form.

## 8. Independent task: keyboard and form audit

Audit a tutor-provided interface with at least five controls and document keyboard, focus, label and error findings.

### Deliverables
- Focus-order map.
- Keyboard-trap result.
- Focus visibility notes.
- Label/instruction findings.
- Error-message improvements.
- Before/after recommendations.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Try[Attempt] --> Check{Goal met safely and inclusively?}
    Check -->|Yes| Record[Record evidence and decision]
    Check -->|No| Diagnose[Name barrier, error or unmet need]
    Diagnose --> Change[Choose one justified change]
    Change --> Retry[Retry with evidence]
    Retry --> Check
~~~

**Text alternative:** Attempt the task, check whether the goal is met safely and inclusively, identify any barrier or error, make a justified change and retry.

## 10. Model answer / checking guidance

A strong audit distinguishes keyboard operability, focus visibility and understandable form semantics instead of treating one successful Tab press as full accessibility.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Tab order accepted because it moves | Check meaning/order. |
| Focus outline removed for aesthetics | Keep visible focus. |
| Placeholder used as only label | Provide persistent label. |
| Error says error | Explain field/problem/recovery. |
| Custom widget tested only with mouse | Test keyboard behavior. |

## 12. Accessibility and inclusive participation

Learners may perform tests with alternative keyboards or switches where available. Do not require mouse use to complete the lesson.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Keyboard operation | 5 |
| Focus order | 5 |
| Focus visibility | 5 |
| Labels/instructions | 5 |
| Error recovery | 5 |
| Independent audit | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if a keyboard-only user remains trapped or unable to complete the core task and the learner treats that as acceptable.

## 14. Quick review
1. What is keyboard focus?
2. What is focus order?
3. What is a keyboard trap?
4. Why is visible focus important?
5. Why is placeholder-only labeling weak?
6. What makes an error message useful?

## 15. Current official references
- W3C WAI Keyboard Accessibility: https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html
- W3C WAI Focus Visible: https://www.w3.org/WAI/WCAG22/Understanding/focus-visible
- W3C WAI Developing Tips for form errors: https://www.w3.org/WAI/tips/developing/

## 16. Next step

**Previous / related:** [ACC02: Readability, Captions, Alt Text, Contrast and Structure](ACC02.md)  
**Next:** [ACC04: Screen Readers, Magnification, Speech Input and Assistive Technologies](ACC04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided practice, independent evidence, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/user validation remains pending.