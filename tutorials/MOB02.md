# MOB02: Mobile Navigation, Forms, Layout and Accessibility

**Module ID:** MOB02  
**Pathway:** Mobile Application Development · Level 4  
**Prerequisites:** [MOB01](MOB01.md), [UX04](UX04.md)  
**Outcome:** Explain, perform or accurately simulate the named beginner task and evaluate its limits.  
**Time:** 3–6 hours  
**Status:** Authored Markdown, not yet novice-tested or generally platform-verified.

## 1. What will we learn?

This exercise uses invented non-sensitive records. Learners start with familiar tasks, examine the output and retain a clear distinction between actual software execution and a paper design.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Home]-->B[Checklist]
 B-->C[Review progress]
 C-->D{Go Back?}
 D-->|Yes|B
 D-->|No|E[Save and finish]
~~~

**Text alternative:** Begin with permitted inputs and a clear user goal, carry out steps in order, check actual result, handle errors and document unresolved issues.

## 3. Terms in plain language

Navigation is movement between screens. Focus order is sequence of keyboard interaction. Semantic label connects control to meaning. Reflow is layout change at narrow widths. Empty state explains what to do with no records.

## 4. Guided real-tool or simulated practical

1. Sketch three fictional screens: Home, Checklist and Progress. Main action goes Home → Checklist → Progress; Back returns to the previous screen while retaining checked choices.
2. Give every screen a heading and one obvious primary action, and keep the Help action discoverable without competing.
3. Add five checkbox controls each with visible text. If implementing HTML, pair input and label with matching id and for attributes. Placeholder alone is not a proper label.
4. Make feedback explicit: Saved on this device appears only **after** persistence succeeds; on failure say Not saved: storage unavailable, Retry.
5. Prepare narrow layout at 320px and 390px. Check text wrapping and scroll behavior; do not crop out the primary button or errors.
6. Record keyboard focus order for an implementable page: first task, second, third, fourth, fifth, review action and help link. Native controls should show focus, including for users not using touch.
7. Add states: empty list, invalid task name, loading, offline and success. Different state messages must be readable, not green/red only.
8. Create a small screen-reader naming checklist and note that static mockups cannot certify actual assistive-technology behavior.
9. Simulate user checks item three, navigates to Progress, taps Back. Expected item three is still selected. Do not claim this actually happened on a device if only drawn on paper.
10. Draft test cases for reset confirmation, keyboard operation, 200% text enlargement, Back navigation, no network and delayed save.

## 5. Guided variation

Confirm Checklist label wraps on a 320px screen. Redesign the button dimensions without truncating its meaning.

## 6. Independent assignment

Produce four-screen mobile wireframe with empty/error/loading/success states, explicit Back semantics, focus order and five accessibility tests.

**Hand in:** Source or annotated plan, output/expected output, privacy notes and a table of test ID, steps, expected, observed, PASS/FAIL/NOT RUN.

## 7. Worked answer and correctness criteria

Correct design preserves edits on Back, reports actual save state with words and provides keyboard/assistive alternatives. A sketch does not prove them implemented.

## 8. Common issues and repairs

Back erases state: persist or preserve; colour-only warnings: add text; missing field label: associate it; focus invisible: visible outline; keyboard covers form: scroll/reflow.

## 9. Questions with answers

Is placeholder enough for field name? No. Does Back imply delete? No. What is empty state? Helpful no-content view. Must status be textual? Yes. Are wireframes live tests? No.

## 10. Assessment rubric

| Category | Marks |
| --- | ---: |
| Understand the problem | 5 |
| Guided attempt or labelled simulation | 5 |
| Independent changed-data task | 5 |
| Correct output/verification | 5 |
| Troubleshooting and risk handling | 5 |
| Clear accessibility and privacy practice | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Software proficiency requires demonstrated actual operation; simulated plans alone are not evidence of execution.

## 11. Offline and accessibility fallback

Use printed data, labelled diagrams, keyboard alternatives and a simple calculator. If a tool is unavailable, label those tasks NOT RUN and explain expected result without fabricating screenshots.

## 12. Next lesson and sources

**Next:** [MOB03](MOB03.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://www.w3.org/WAI/tutorials/forms/

**Editorial QA:** Written materials have not been assessed with independent new learners or certified as deployment-ready.
