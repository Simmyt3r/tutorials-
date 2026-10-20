# UX-T03: diagrams.net: Draw a Task Flow and Sitemap That Balance

**Module ID:** UX-T03  
**Track:** UX practical software laboratory · Level 4  
**Prerequisites:** [UX02](UX02.md), [DFD04](DFD04.md)  
**Tool:** diagrams.net (app.diagrams.net) in browser or available desktop edition; local file storage route.  
**Outcome:** Make a testable UX artefact and document what its interactions do and do not prove.  
**Estimated time:** 3–5 hours  
**Status:** Authored written lab, external tool/environment and novice testing pending.  
**Privacy:** Use permitted fictional accounts, data and sample screens only.

## 1. Tool goal and working result

A visually appealing screen is a hypothesis about a useful workflow. The goal is to create, navigate and inspect a simple practice model while recording real evidence instead of asserting that the prototype is a finished product.

## 2. Workflow diagram

~~~mermaid
flowchart TD
 A[Define user goal]-->B[Draw sitemap]
 B-->C[Draw normal task]
 C-->D[Add decision and failure]
 D-->E[Review labels and direction]
 E-->F[Save drawio and export PNG]
~~~

**Text alternative:** Create an accessible task flow or page, test controls and feedback, fix observed barriers, and report limits of the chosen tool.

## 3. Guided practical: step by step

1. Open diagrams.net at https://app.diagrams.net using an authorized browser and choose local device storage if acceptable. Do not upload sensitive designs to an unknown cloud.
2. Create a blank diagram called Practice Ordering Journey. Open shapes menu and add rectangles for Home, Services, Print Request, Review, Status and Help.
3. Connect the sitemap Home → Services → Print Request; Home → Status and Home → Help. Write each connection direction clearly, avoiding disconnected boxes.
4. On second page or area draw flow: Start → select practice print → review details → validate → submit → show receipt, with diamond Is required file selected?
5. From No branch lead to informative error and return to Select; from Yes branch lead to submit. A decision that leads only to success misses recovery logic.
6. Add an imagined user note: Status reference LAB-01 is a fake exercise number. Put no real student identifiers or payment information in a public screenshot.
7. Align diagram elements with grid, distinct labels and few crossing edges. Provide text alternative in Markdown listing nodes/branches in order.
8. Save editable .drawio file to practice directory and export PNG/SVG only if supported. Reopen .drawio, inspect text and arrowheads; exported image is not the only source.
9. Explain that a UX task flow shows user decisions, while a DFD focuses on data movements; do not call them interchangeable.

## 4. Guided variation

The file is missing: add a No branch looping back to selection. Show how message preserves other safe details.

## 5. Independent exercise

Create a two-page sitemap/task-flow for fictional study group signup with 7 nodes, one decision, two error recoveries, an editable source and text walkthrough.

**Hand in:** Design source/project or local HTML, exported visual if created, expected/observed checklist, privacy note and alt description. A simulation must be labelled simulated.

## 6. Answer key and verification

Expected diagram has an unambiguous start, review before submit, receipt, help path, and explicit failure recovery. The editable .drawio must be saved if real tool was used.

## 7. Troubleshooting

Arrow connected to empty space -> attach nodes; no No branch -> add recovery; save only PNG -> retain drawio; diagram falsely claimed user-tested -> mark conceptual.

## 8. Review questions and answers

Rectangle meaning? Process/page. Decision shape? Diamond. Why save drawio? Editability. Is task flow same as DFD? No. Need failure branch? Yes.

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

**Next:** [UX-T04](UX-T04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://www.drawio.com/doc/

**Author QA:** No private Figma/Penpot account access, test participant, browser execution or classroom validation is asserted merely by writing these steps.
