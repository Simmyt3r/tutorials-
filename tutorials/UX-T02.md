# UX-T02: Penpot: Open-Source Responsive Components and Prototyping

**Module ID:** UX-T02  
**Track:** UX practical software laboratory · Level 4  
**Prerequisites:** [UX03](UX03.md), [UX04](UX04.md)  
**Tool:** Penpot web or authorized self-host, account and internet subject to workspace; free/open-source option.  
**Outcome:** Make a testable UX artefact and document what its interactions do and do not prove.  
**Estimated time:** 3–5 hours  
**Status:** Authored written lab, external tool/environment and novice testing pending.  
**Privacy:** Use permitted fictional accounts, data and sample screens only.

## 1. Tool goal and working result

A visually appealing screen is a hypothesis about a useful workflow. The goal is to create, navigate and inspect a simple practice model while recording real evidence instead of asserting that the prototype is a finished product.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Create design]-->B[Board and grids]
 B-->C[Reusable input/button]
 C-->D[Link flows]
 D-->E[Preview states]
 E-->F[Save handoff notes]
~~~

**Text alternative:** Create an accessible task flow or page, test controls and feedback, fix observed barriers, and report limits of the chosen tool.

## 3. Guided practical: step by step

1. Access an approved Penpot workspace. Create fictional project Study Desk Booking with new design file.
2. Use Board tool to create desktop/phone boards. Name them Start, Booking and Receipt. Do not insert actual student photographs, addresses or email.
3. On Start place title and one primary Book practice session button. Booking contains labelled purpose and invented time choice. Receipt uses fictional number LAB-BOOK-03 with text status Pending review.
4. Align content using layout/grid/constraint tools as available. Create a reusable button component or named group and use consistent spacing and typography.
5. Add an input design with label, example and explicit error text 'Select a session time' rather than an unexplained red frame.
6. Select Prototype tools and link Start → Booking → Receipt. Test via preview/play navigation; if the available edition's controls differ record actual labels and outcome.
7. Check keyboard/focus expectations; a visual Penpot prototype alone is not a fully functional coded UI and cannot certify screen-reader behavior.
8. Compare a narrow phone board to desktop board. Text must reflow without truncation and primary action stay visible. Check labels independent of colour.
9. Export/preserve an accessible description, link/asset manifest and test table. Never claim the mock has created a live booking.

## 4. Guided variation

Create a declined mock receipt with correction route, not a dead end. Which component can be reused with a changed status label?

## 5. Independent exercise

Build four-board mock registration flow for a fictional digital café with a reusable button, one form field, error state and support route. Record preview pass/fail/not-run.

**Hand in:** Design source/project or local HTML, exported visual if created, expected/observed checklist, privacy note and alt description. A simulation must be labelled simulated.

## 6. Answer key and verification

All main screens have meaningful titles, consistent component styles, working preview links if tested, and explicit mock status and limitations.

## 7. Troubleshooting

Objects off board -> constrain layout; missing prototype link -> inspect destination; loss of account -> retain paper plan; contrast untested -> log pending.

## 8. Review questions and answers

Board? Canvas frame. Component? Reusable object. Prototype equals live app? No. Label needed? Yes. What protects private records? Synthetic content and restricted access.

## 9. Assessment rubric

| Criterion | Marks |
| --- | ---: |
| Tool access and task comprehension | 5 |
| Guided operations / labelled simulation | 5 |
| Independent changed-data task | 5 |
| Actual output and navigation test | 5 |
| Accessibility and error recovery | 5 |
| Responsible documentation and privacy | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30 with no misleading accessibility or user-research claim. Paper-only routes are not certification of live software skill.

## 10. Low bandwidth and accessibility route

Create labelled paper frames and read-aloud navigation scripts; support alternative input where appropriate and distinguish design assumptions from genuine screen-reader testing.

## 11. Next and official documentation

**Next:** [UX-T03](UX-T03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://help.penpot.app/

**Author QA:** No private Figma/Penpot account access, test participant, browser execution or classroom validation is asserted merely by writing these steps.
