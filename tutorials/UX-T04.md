# UX-T04: Browser Accessibility Inspector: Labels, Focus and Contrast

**Module ID:** UX-T04  
**Track:** UX practical software laboratory · Level 4  
**Prerequisites:** [UX04](UX04.md), [UX05](UX05.md)  
**Tool:** Chrome or Firefox developer tools, on a controlled local HTML practice page. Inspect only permitted websites.  
**Outcome:** Make a testable UX artefact and document what its interactions do and do not prove.  
**Estimated time:** 3–5 hours  
**Status:** Authored written lab, external tool/environment and novice testing pending.  
**Privacy:** Use permitted fictional accounts, data and sample screens only.

## 1. Tool goal and working result

A visually appealing screen is a hypothesis about a useful workflow. The goal is to create, navigate and inspect a simple practice model while recording real evidence instead of asserting that the prototype is a finished product.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Open authorized page]-->B[Inspect semantic controls]
 B-->C[Check keyboard/focus]
 C-->D[Measure contrast]
 D-->E[Fix HTML]
 E-->F[Retest and log]
~~~

**Text alternative:** Create an accessible task flow or page, test controls and feedback, fix observed barriers, and report limits of the chosen tool.

## 3. Guided practical: step by step

1. Work with a local HTML file from an authorized instructor or create one containing a heading, one labelled input, submit button, and simple success/error message. Do not inspect private accounts or access other people's content.
2. Create **intentional** test defect on a copied version: a text field with only placeholder Enter code and no associated label; add an unlabelled decorative clickable div. Clearly mark it a practice defect.
3. Open page in supported browser. Press F12 or use Inspect to open developer tools. Locate Elements/Inspector, Console and accessibility panel or accessibility tree as provided by the version.
4. Select the input and inspect whether its computed accessible name is empty. Verify actual result; Chrome and Firefox panels differ, so use names shown by installed version.
5. Replace with a proper label associated using for/id, e.g. label for practice_code and input id practice_code, not a placeholder alone. Use semantic button rather than a clickable nonfocusable div.
6. Close developer tools temporarily; press Tab from start of page. Verify focus order, visible focus indicator, keyboard activation and that no information exists only as colour.
7. Use built-in colour picker contrast tools or a permitted checker to measure final foreground/background ratio. Do not invent measured PASS, and understand automated tools alone cannot cover every WCAG requirement.
8. Resize viewport around 320px and increase text zoom. Check labels wrap and buttons remain visible; log any overflow.
9. Create a test table with condition, expected, observed, PASS/FAIL/NOT RUN, fix and retest. No single audit screenshot certifies production accessibility.

## 4. Guided variation

An unlabeled icon-only button appears as Button to screen reader without purpose. Add visible text or accessible name and retest focus.

## 5. Independent exercise

Audit an invented four-control local signup form using browser inspector: one heading, two fields, submit and help link. Include manual focus order, error description, contrast measurement only if taken and three remediation notes.

**Hand in:** Design source/project or local HTML, exported visual if created, expected/observed checklist, privacy note and alt description. A simulation must be labelled simulated.

## 6. Answer key and verification

Correct audit shows semantic labels, keyboard reachable actions, focus visibility, truthful contrast results, and a logged retest after fixes. Static HTML text alone does not establish a measured browser audit.

## 7. Troubleshooting

F12 unavailable on mobile -> use permitted desktop equivalent/paper prep; accessibility pane missing -> inspect browser/version; false colour pass -> measure proper pair; CSS focus hidden -> restore visible focus.

## 8. Review questions and answers

Placeholder counts as full label? No. Does div act like button automatically? No. How inspect focus? Tab. Do automated tests catch all barriers? No. What makes PASS valid? Execution plus evidence.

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

**Next:** [MED01](MED01.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://developer.chrome.com/docs/devtools/accessibility/reference/

**Author QA:** No private Figma/Penpot account access, test participant, browser execution or classroom validation is asserted merely by writing these steps.
