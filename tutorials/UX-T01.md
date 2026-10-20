# UX-T01: Figma: Build and Preview a Three-Screen Mobile Prototype

**Module ID:** UX-T01  
**Track:** UX practical software laboratory · Level 4  
**Prerequisites:** [UX03](UX03.md), [UX04](UX04.md)  
**Tool:** Figma editor, authorized account and internet. Accessibility/prototype capabilities vary by account/device.  
**Outcome:** Make a testable UX artefact and document what its interactions do and do not prove.  
**Estimated time:** 3–5 hours  
**Status:** Authored written lab, external tool/environment and novice testing pending.  
**Privacy:** Use permitted fictional accounts, data and sample screens only.

## 1. Tool goal and working result

A visually appealing screen is a hypothesis about a useful workflow. The goal is to create, navigate and inspect a simple practice model while recording real evidence instead of asserting that the prototype is a finished product.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Design file]-->B[Three mobile frames]
 B-->C[Reusable buttons]
 C-->D[Prototype links]
 D-->E[Present and inspect]
 E-->F[Keyboard/a11y report]
~~~

**Text alternative:** Create an accessible task flow or page, test controls and feedback, fix observed barriers, and report limits of the chosen tool.

## 3. Guided practical: step by step

1. In an authorized Figma account create a new design file named Practice Print Request, with no real school or student data.
2. Use Frame tool to create three mobile-sized screens (choose a common phone preset). Label them Home, Review and Status in the Layers panel.
3. Home: heading New print request, primary action Start, secondary Help. Review: fictional quantity 2, practice file demo.pdf, action Confirm. Status: fictional reference LAB-01 and state Pending, not Paid.
4. Define a primary button component with readable text and a visible focus specification. Use reusable instances for Start and Confirm, keeping their text different but style consistent.
5. Choose Prototype tab in the right sidebar. Connect Start to Review, Confirm to Status. Set Home as a flow starting point if offered.
6. Use Preview/Present to click through both links; if the screen has no wired transition, record FAIL. The prototype does not submit a real order.
7. Attempt keyboard navigation in the current Figma prototype environment; official Figma accessibility mode is limited to certain desktop browser/app and supported screen-reader combinations. A simulated keyboard path is not proof of screen-reader support.
8. At 320px effective width look for clipped button labels. Document text contrast and focus order as tested or NOT RUN. Avoid sharing team details or live project URLs without permission.
9. Write handoff notes: each screen title, button action, success/error state, source version, evidence and limitations.

## 4. Guided variation

Insert a fourth Error frame explaining 'Practice file required'. Link Review's invalid state to Error, with Back returning to Review; ensure the request is not falsely called submitted.

## 5. Independent exercise

Build a separate four-frame study-group invite prototype with actionable links, a single button component, success and failure messages, and a six-step test record. Export screenshots only if permitted.

**Hand in:** Design source/project or local HTML, exported visual if created, expected/observed checklist, privacy note and alt description. A simulation must be labelled simulated.

## 6. Answer key and verification

A valid submission contains navigable screen links and honest verification that preview followed Start → Review → Status. A clickable mock cannot establish backend or accessible production implementation.

## 7. Troubleshooting

Prototype skips screen -> correct interaction target; disabled-looking component still clickable -> define state properly; no accessible labels -> revise layer names/annotations; account blocked -> paper alternative.

## 8. Review questions and answers

What is frame? Design screen. Component? Reusable element. Prototype tab purpose? Interactions. Does Present test backend? No. Are all Figma mobile previews guaranteed screen-reader access? No.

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

**Next:** [UX-T02](UX-T02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://help.figma.com/hc/en-us/articles/360040314193-Guide-to-prototyping-in-Figma

**Author QA:** No private Figma/Penpot account access, test participant, browser execution or classroom validation is asserted merely by writing these steps.
